#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Thêm hoặc tắt/mở món trong data/mon_thit.csv và data/mon_rau.csv."""

import csv
import os
import argparse

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THIT_CSV = os.path.join(BASE_DIR, "data", "mon_thit.csv")
RAU_CSV = os.path.join(BASE_DIR, "data", "mon_rau.csv")

NHOM_HOP_LE = ["goi", "nuong", "xao_kho", "hap"]
THIT_FIELDS = ["id", "ten_mon", "nhom", "ghi_chu", "active"]
RAU_FIELDS = ["id", "ten_mon", "ghi_chu", "active"]


def doc_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def ghi_csv(path, rows, fieldnames):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def them_mon_thit(ten_mon, nhom, ghi_chu=""):
    if nhom not in NHOM_HOP_LE:
        raise SystemExit("Nhóm không hợp lệ: %s. Chọn 1 trong: %s" % (nhom, ", ".join(NHOM_HOP_LE)))
    rows = doc_csv(THIT_CSV)
    new_id = max([int(r["id"]) for r in rows], default=0) + 1
    rows.append({"id": str(new_id), "ten_mon": ten_mon, "nhom": nhom, "ghi_chu": ghi_chu, "active": "1"})
    ghi_csv(THIT_CSV, rows, THIT_FIELDS)
    print("Đã thêm món thịt #%d: %s (%s)" % (new_id, ten_mon, nhom))


def them_mon_rau(ten_mon, ghi_chu=""):
    rows = doc_csv(RAU_CSV)
    new_id = max([int(r["id"]) for r in rows], default=0) + 1
    rows.append({"id": str(new_id), "ten_mon": ten_mon, "ghi_chu": ghi_chu, "active": "1"})
    ghi_csv(RAU_CSV, rows, RAU_FIELDS)
    print("Đã thêm món rau #%d: %s" % (new_id, ten_mon))


def doi_trang_thai(loai, id_mon, active):
    path = THIT_CSV if loai == "thit" else RAU_CSV
    fields = THIT_FIELDS if loai == "thit" else RAU_FIELDS
    rows = doc_csv(path)
    tim_thay = False
    for r in rows:
        if r["id"] == str(id_mon):
            r["active"] = "1" if active else "0"
            tim_thay = True
    if not tim_thay:
        raise SystemExit("Không tìm thấy món id=%s trong %s" % (id_mon, path))
    ghi_csv(path, rows, fields)
    print("Đã %s món id=%s" % ("bật lại" if active else "tắt", id_mon))


def main():
    parser = argparse.ArgumentParser(description="Thêm hoặc tắt/mở món trong danh sách thực đơn")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_thit = sub.add_parser("them-thit", help="Thêm món thịt mới")
    p_thit.add_argument("--ten", required=True)
    p_thit.add_argument("--nhom", required=True, choices=NHOM_HOP_LE)
    p_thit.add_argument("--ghi-chu", default="")

    p_rau = sub.add_parser("them-rau", help="Thêm món rau mới")
    p_rau.add_argument("--ten", required=True)
    p_rau.add_argument("--ghi-chu", default="")

    p_tat = sub.add_parser("tat", help="Tắt (ẩn) một món theo id, không xóa khỏi file")
    p_tat.add_argument("--loai", required=True, choices=["thit", "rau"])
    p_tat.add_argument("--id", required=True, type=int)

    p_mo = sub.add_parser("mo", help="Bật lại một món đã tắt")
    p_mo.add_argument("--loai", required=True, choices=["thit", "rau"])
    p_mo.add_argument("--id", required=True, type=int)

    args = parser.parse_args()
    if args.cmd == "them-thit":
        them_mon_thit(args.ten, args.nhom, args.ghi_chu)
    elif args.cmd == "them-rau":
        them_mon_rau(args.ten, args.ghi_chu)
    elif args.cmd == "tat":
        doi_trang_thai(args.loai, args.id, active=False)
    elif args.cmd == "mo":
        doi_trang_thai(args.loai, args.id, active=True)


if __name__ == "__main__":
    main()
