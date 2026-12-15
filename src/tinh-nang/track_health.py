#!/usr/bin/env python3
"""Kiểm sức khỏe track nhãn (tính năng CVAT đề xuất #1–#4) — nhóm CHILLCUNGAI.

Chỉ đọc labels.csv + support.csv + ego.json (không cần dự đoán), đúng thứ người gán nhãn
thấy trong CVAT, và đưa ra 4 loại cảnh báo theo từng track nhãn:

  SIZE   kích thước l, w hoặc h nhảy quá 1,3 lần giữa hai frame liền kề của cùng track
  YAW    hướng yaw đổi quá 90° giữa hai frame liền kề (thường là lật 180°)
  EMPTY  hộp nhãn có 0 điểm LiDAR (theo support.csv)
  BREAK  track kết thúc rồi một track cùng class bắt đầu gần đó trong <= 3 frame
         (đã bù chuyển động xe thu) -> gợi ý nối track / nghi đổi ID nhãn

Sau đó đo tác dụng: người kiểm chỉ phải xem các hộp bị cảnh báo thay vì toàn bộ hộp,
và (nếu có dự đoán) bao nhiêu episode size/yaw/id của evalkit trùng với cảnh báo.

  python src/tinh-nang/track_health.py                    # 5 sequence, in bảng tóm tắt
  python src/tinh-nang/track_health.py --seq sequence_01 --list
  python src/tinh-nang/track_health.py --out ket-qua/track_health.json
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import sys
from pathlib import Path

import numpy as np

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # console Windows mặc định cp1252

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from evalkit import SEQS, build_episodes, load_seq, match_all  # noqa: E402
from evalkit.core import _track_rows, wrap  # noqa: E402

SIZE_RATIO = 1.3
YAW_DEG = 90.0
BREAK_FRAMES = 3
BREAK_DIST = 3.0  # m, sau khi bù chuyển động xe thu
KINDS = ("SIZE", "YAW", "EMPTY", "BREAK")


def _to_frame(seq, xy, f_from, f_to):
    """Đưa điểm (x, y) từ hệ frame f_from sang f_to bằng chuỗi ma trận ego. None nếu qua khoảng đứt."""
    p = np.array([xy[0], xy[1], 1.0])
    for k in range(f_from + 1, f_to + 1):
        T = seq["ego"][k]
        if T is None:
            return None
        p = T @ p
    return p[:2]


def check_seq(seq) -> list[dict]:
    """Trả danh sách cảnh báo cho một sequence."""
    L = seq["labels"]
    tracks = _track_rows(L)
    alerts = []

    def add(kind, tid, f, row, **num):
        alerts.append({"seq": seq["name"], "kind": kind, "track": tid, "frame": f, "row": row, **num})

    for tid, rows in tracks.items():
        for a, b in zip(rows[:-1], rows[1:]):
            fa, fb = int(L["frame"][a]), int(L["frame"][b])
            if fb != fa + 1:
                continue
            ba, bb = L["box"][a], L["box"][b]
            ratio = np.maximum(bb[3:6], 1e-3) / np.maximum(ba[3:6], 1e-3)
            r = float(np.exp(np.abs(np.log(ratio))).max())
            if r > SIZE_RATIO:
                add("SIZE", tid, fb, b, ratio=round(r, 2),
                    lwh_before=[round(float(x), 2) for x in ba[3:6]],
                    lwh_after=[round(float(x), 2) for x in bb[3:6]])
            dyaw = abs(math.degrees(float(wrap(bb[6] - ba[6]))))
            if dyaw > YAW_DEG:
                add("YAW", tid, fb, b, dyaw_deg=round(dyaw, 1))
        for r_ in rows:
            f = int(L["frame"][r_])
            s = seq["support"].get(("label", f, tid))
            if s is not None and s[0] == 0:
                add("EMPTY", tid, f, r_, n_points=0, dist=round(s[1], 1))

    # BREAK: track A kết thúc ở fa, track B (cùng class) bắt đầu ở fb trong (fa, fa + BREAK_FRAMES]
    ends = {tid: rows[-1] for tid, rows in tracks.items()}
    starts = {tid: rows[0] for tid, rows in tracks.items()}
    last_frame = seq["n_frames"] - 1
    for ta, ra in ends.items():
        fa = int(L["frame"][ra])
        if fa >= last_frame:
            continue
        best = None
        for tb, rb in starts.items():
            if tb == ta:
                continue
            fb = int(L["frame"][rb])
            if not (fa < fb <= fa + BREAK_FRAMES) or L["cls"][ra] != L["cls"][rb]:
                continue
            p = _to_frame(seq, L["box"][ra][:2], fa, fb)
            gap = p is None
            if gap:
                p = L["box"][ra][:2]
            d = float(math.hypot(L["box"][rb][0] - p[0], L["box"][rb][1] - p[1]))
            if d <= BREAK_DIST * (2 if gap else 1) and (best is None or d < best[0]):
                best = (d, tb, fb, rb, gap)
        if best:
            d, tb, fb, rb, gap = best
            add("BREAK", ta, fb, rb, next_track=tb, end_frame=fa, dist_m=round(d, 2), across_gap=gap)
    alerts.sort(key=lambda a: (a["frame"], a["kind"], a["track"]))
    return alerts


def coverage(seq, alerts) -> dict:
    """Bao nhiêu episode size/yaw/id (phía nhãn) của evalkit chạm vào cảnh báo cùng track trong ±2 frame."""
    eps = [e for e in build_episodes(seq, match_all(seq)) if e["type"] in ("size", "yaw", "id") and e["side"] == "L"]
    by_track = collections.defaultdict(list)
    for a in alerts:
        by_track[a["track"]].append(a["frame"])
        if a["kind"] == "BREAK":
            by_track[a["next_track"]].append(a["frame"])
    hit = sum(1 for e in eps if any(e["f0"] - 2 <= f <= e["f1"] + 2 for f in by_track.get(e["track"], ())))
    return {"eps": len(eps), "hit": hit}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seq", default="all", help="sequence_0X hoặc all (mặc định)")
    ap.add_argument("--pack", help="đường dẫn student_pack/ (mặc định tự tìm)")
    ap.add_argument("--list", action="store_true", help="in từng cảnh báo")
    ap.add_argument("--no-coverage", action="store_true", help="bỏ đối chiếu với episode evalkit")
    ap.add_argument("--out", help="ghi cảnh báo ra JSON (thư mục ket-qua/ bị .gitignore, không commit)")
    a = ap.parse_args(argv)
    seqs = SEQS if a.seq == "all" else [a.seq if a.seq.startswith("sequence_") else f"sequence_{int(a.seq):02d}"]

    all_alerts, rows, tot = [], [], collections.Counter()
    for s in seqs:
        seq = load_seq(s, a.pack)
        al = check_seq(seq)
        all_alerts += al
        cnt = collections.Counter(x["kind"] for x in al)
        n_box = len(seq["labels"]["id"])
        n_trk = len(set(seq["labels"]["id"].tolist()))
        flagged_rows = len({x["row"] for x in al})
        bad_trk = len({x["track"] for x in al})
        cov = {"eps": 0, "hit": 0} if a.no_coverage else coverage(seq, al)
        rows.append((s, n_box, n_trk, cnt, flagged_rows, bad_trk, cov))
        tot.update(cnt)
        tot.update({"_box": n_box, "_trk": n_trk, "_flag": flagged_rows, "_bad": bad_trk,
                    "_eps": cov["eps"], "_hit": cov["hit"]})

    print(f"Kiểm sức khỏe track nhãn · SIZE>{SIZE_RATIO}x · YAW>{YAW_DEG:.0f}° · EMPTY=0 điểm · "
          f"BREAK<={BREAK_FRAMES} frame & <={BREAK_DIST} m")
    head = f"{'sequence':<13}{'hộp':>7}{'track':>7}" + "".join(f"{k:>7}" for k in KINDS) + \
        f"{'hộp cần xem':>13}{'track lỗi':>11}{'phủ ep':>9}"
    print(head)
    for s, n_box, n_trk, cnt, fl, bt, cov in rows:
        pc = f"{cov['hit']}/{cov['eps']}" if cov["eps"] else "-"
        print(f"{s:<13}{n_box:>7}{n_trk:>7}" + "".join(f"{cnt[k]:>7}" for k in KINDS) +
              f"{fl:>13}{bt:>11}{pc:>9}")
    if len(rows) > 1:
        pc = f"{tot['_hit']}/{tot['_eps']}" if tot["_eps"] else "-"
        print(f"{'GỘP':<13}{tot['_box']:>7}{tot['_trk']:>7}" + "".join(f"{tot[k]:>7}" for k in KINDS) +
              f"{tot['_flag']:>13}{tot['_bad']:>11}{pc:>9}")

    n_alert = sum(tot[k] for k in KINDS)
    share = tot["_flag"] / tot["_box"] if tot["_box"] else float("nan")
    print(f"\nTác dụng: {n_alert} cảnh báo tự động trên {tot['_trk']} track; người kiểm chỉ cần xem "
          f"{tot['_flag']}/{tot['_box']} hộp ({share:.1%}) thay vì rà toàn bộ {tot['_box']} hộp.")
    if tot["_eps"]:
        print(f"Đối chiếu evalkit: {tot['_hit']}/{tot['_eps']} episode size/yaw/id phía nhãn "
              f"({tot['_hit'] / tot['_eps']:.1%}) có cảnh báo cùng track trong ±2 frame.")

    if a.list:
        print(f"\n{'sequence':<13}{'loại':<7}{'track':>7}{'frame':>7}  chi tiết")
        for x in all_alerts:
            det = {k: v for k, v in x.items() if k not in ("seq", "kind", "track", "frame", "row")}
            print(f"{x['seq']:<13}{x['kind']:<7}{x['track']:>7}{x['frame']:>7}  {det}")
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(json.dumps(all_alerts, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"\nĐã ghi {len(all_alerts)} cảnh báo vào {a.out} (không commit tệp này).")


if __name__ == "__main__":
    main()
