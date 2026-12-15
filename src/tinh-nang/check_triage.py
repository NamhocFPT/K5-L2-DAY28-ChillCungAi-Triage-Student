#!/usr/bin/env python3
"""Kiểm triage.json trước phút 90 và in bảng đếm nguyên nhân gốc cho T6 — nhóm CHILLCUNGAI.

  python src/tinh-nang/check_triage.py                       # kiểm ket-qua/triage.json với ket-qua/sample40.json
  python src/tinh-nang/check_triage.py a.json b.json c.json d.json --merge ket-qua/triage.json

Kiểm: đủ mọi episode trong sample40, không thừa, không trùng (trùng thì báo, giữ bản sau cùng),
mã root_cause hợp lệ (LBL/MDL/SNS/PRC), evidence có ít nhất một con số.
Chỉ in mã episode và số đếm, không in số liệu từng hộp.
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

CODES = ("LBL", "MDL", "SNS", "PRC")
TYPES = ("miss", "fp", "id", "cls", "yaw", "size")


def ep_type(ep: str) -> str:
    parts = ep.split("-")
    return parts[1] if len(parts) > 1 else "?"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", default=["ket-qua/triage.json"], help="một hoặc nhiều tệp triage")
    ap.add_argument("--sample", default="ket-qua/sample40.json")
    ap.add_argument("--merge", help="ghi bản hợp nhất ra tệp này")
    a = ap.parse_args(argv)

    sample = json.loads(Path(a.sample).read_text(encoding="utf-8"))["sample"]
    merged, problems = {}, []
    for fn in a.files:
        for item in json.loads(Path(fn).read_text(encoding="utf-8")):
            ep = item.get("ep", "")
            if ep in merged and merged[ep] != item:
                problems.append(f"TRÙNG  {ep}: '{merged[ep].get('root_cause')}' ({fn} ghi đè bằng '{item.get('root_cause')}')")
            merged[ep] = item

    for ep, it in merged.items():
        if ep not in sample:
            problems.append(f"THỪA   {ep} không có trong sample40")
        if it.get("root_cause") not in CODES:
            problems.append(f"MÃ SAI {ep}: root_cause = {it.get('root_cause')!r}")
        if not re.search(r"\d", it.get("evidence", "")):
            problems.append(f"KHÔNG SỐ {ep}: evidence chưa có con số")
    missing = [ep for ep in sample if ep not in merged]
    problems += [f"THIẾU  {ep}" for ep in missing]

    have = sum(1 for ep in sample if ep in merged)
    with_num = sum(1 for ep in sample if ep in merged and re.search(r"\d", merged[ep].get("evidence", "")))
    print(f"Đã gán {have}/{len(sample)} · evidence có số {with_num}/{len(sample)} · {len(problems)} vấn đề")
    for p in problems:
        print("  " + p)

    # bảng đếm cho T6: nguyên nhân × loại episode (chỉ episode thuộc mẫu)
    tab = collections.Counter((merged[ep].get("root_cause"), ep_type(ep)) for ep in sample if ep in merged)
    print(f"\n{'mã':<6}" + "".join(f"{t:>6}" for t in TYPES) + f"{'tổng':>7}{'tỉ lệ':>9}")
    for c in CODES:
        n = sum(tab[(c, t)] for t in TYPES)
        share = f"{n}/{have}" if have else "-"
        print(f"{c:<6}" + "".join(f"{tab[(c, t)]:>6}" for t in TYPES) + f"{n:>7}{share:>9}")
    print(f"{'tổng':<6}" + "".join(f"{sum(tab[(c, t)] for c in CODES):>6}" for t in TYPES) + f"{have:>7}")
    # cảnh báo gán hàng loạt theo loại lỗi (bị trừ điểm theo RUBRIC)
    for t in TYPES:
        col = [tab[(c, t)] for c in CODES]
        if sum(col) >= 4 and max(col) == sum(col):
            print(f"Lưu ý: mọi {sum(col)} episode '{t}' cùng một mã — kiểm lại để tránh gán hàng loạt theo loại lỗi.")

    if a.merge:
        out = [merged[ep] for ep in sample if ep in merged]
        Path(a.merge).write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"\nĐã ghi {len(out)} mục (theo thứ tự sample40) vào {a.merge}.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
