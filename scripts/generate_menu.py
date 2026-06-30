#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trộn data/mon_thit.csv và data/mon_rau.csv thành thực đơn 7 ngày, xuất thuc_don_tuan.html.

Quy tắc:
- Mỗi bữa một món thịt chính, không lặp lại trong cả tuần.
- Nếu món chính thuộc nhóm "goi" thì ghép thêm một món thịt khác (ưu tiên không phải gỏi).
- Nếu món chính không phải gỏi thì ghép thêm một món rau.
"""

import csv
import os
import random
import argparse
import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THIT_CSV = os.path.join(BASE_DIR, "data", "mon_thit.csv")
RAU_CSV = os.path.join(BASE_DIR, "data", "mon_rau.csv")
OUT_HTML = os.path.join(BASE_DIR, "thuc_don_tuan.html")

NGAY = ["Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7", "Chủ nhật"]
BUA = ["Trưa", "Tối"]
NHOM_LABEL = {"goi": "Gỏi", "nuong": "Nướng / Áp chảo", "xao_kho": "Xào / Kho", "hap": "Hấp"}


def doc_csv_active(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [r for r in csv.DictReader(f) if r.get("active", "1") == "1"]


def tao_thuc_don(seed=None):
    if seed is not None:
        random.seed(seed)

    mon_thit = doc_csv_active(THIT_CSV)
    mon_rau = doc_csv_active(RAU_CSV)

    so_bua = len(NGAY) * len(BUA)
    if len(mon_thit) < so_bua:
        raise SystemExit(
            "Chỉ có %d món thịt đang active, cần ít nhất %d để xếp đủ %d bữa không lặp lại. "
            "Hãy thêm món bằng add_dish.py hoặc bật lại món đã tắt."
            % (len(mon_thit), so_bua, so_bua)
        )

    pool = list(mon_thit)
    random.shuffle(pool)
    rau_con_lai = list(mon_rau)
    random.shuffle(rau_con_lai)

    thuc_don = []
    for ngay in NGAY:
        for bua in BUA:
            if not pool:
                raise SystemExit("Hết món thịt active giữa đường, hãy thêm món rồi chạy lại.")
            mon_chinh = pool.pop(0)

            if mon_chinh["nhom"] == "goi":
                mon_phu = None
                for k, m in enumerate(pool):
                    if m["nhom"] != "goi":
                        mon_phu = pool.pop(k)
                        break
                if mon_phu is None:
                    if pool:
                        mon_phu = pool.pop(0)
                    else:
                        raise SystemExit("Không còn món thịt để ghép cho bữa gỏi, hãy thêm món.")
                mon_kem = {"loai": "thit", "ten_mon": mon_phu["ten_mon"]}
            else:
                if rau_con_lai:
                    mon_r = rau_con_lai.pop()
                elif mon_rau:
                    mon_r = random.choice(mon_rau)
                else:
                    mon_r = {"ten_mon": "(chưa có món rau trong data/mon_rau.csv)"}
                mon_kem = {"loai": "rau", "ten_mon": mon_r["ten_mon"]}

            thuc_don.append({
                "ngay": ngay,
                "bua": bua,
                "mon_chinh": mon_chinh["ten_mon"],
                "nhom": mon_chinh["nhom"],
                "mon_kem": mon_kem,
            })
    return thuc_don


def render_html(thuc_don):
    ngay_tao = datetime.date.today().strftime("%d/%m/%Y")
    day_blocks = []
    for ngay in NGAY:
        meal_blocks = []
        for b in [x for x in thuc_don if x["ngay"] == ngay]:
            nhom_label = NHOM_LABEL.get(b["nhom"], b["nhom"])
            kem_label = "Thêm món thịt" if b["mon_kem"]["loai"] == "thit" else "Rau ăn kèm"
            meal_blocks.append(
                '<div class="meal">'
                '<div class="meal-time">%s</div>'
                '<div class="meal-main">%s <span class="tag">%s</span></div>'
                '<div class="meal-side">%s: %s</div>'
                "</div>" % (b["bua"], b["mon_chinh"], nhom_label, kem_label, b["mon_kem"]["ten_mon"])
            )
        day_blocks.append(
            '<div class="day-card"><div class="day-title">%s</div>%s</div>'
            % (ngay, "".join(meal_blocks))
        )

    return """<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Thực đơn tuần</title>
<style>
  :root {
    --bg: #fafafa;
    --card-bg: #ffffff;
    --accent: #2f9e6e;
    --text: #2b2b2b;
    --muted: #7a7a7a;
    --tag-bg: #eaf6ef;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    padding: 16px;
    background: var(--bg);
    font-family: Verdana, Geneva, sans-serif;
    color: var(--text);
  }
  .container { max-width: 480px; margin: 0 auto; }
  .header { text-align: center; margin-bottom: 20px; }
  .header h1 { font-size: 20px; margin: 0 0 4px; color: var(--accent); }
  .header p { margin: 0; font-size: 12px; color: var(--muted); }
  .day-card {
    background: var(--card-bg);
    border-radius: 14px;
    padding: 14px 16px;
    margin-bottom: 14px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
  }
  .day-title {
    font-size: 15px;
    font-weight: bold;
    color: var(--accent);
    margin-bottom: 8px;
    border-bottom: 1px solid #eee;
    padding-bottom: 6px;
  }
  .meal { padding: 8px 0; }
  .meal + .meal { border-top: 1px dashed #eee; }
  .meal-time { font-size: 11px; text-transform: uppercase; color: var(--muted); letter-spacing: 0.5px; }
  .meal-main { font-size: 15px; font-weight: bold; margin: 2px 0 4px; }
  .tag {
    font-size: 10px;
    font-weight: normal;
    background: var(--tag-bg);
    color: var(--accent);
    padding: 2px 6px;
    border-radius: 8px;
    margin-left: 4px;
  }
  .meal-side { font-size: 13px; color: var(--muted); }
  .footer { text-align: center; font-size: 11px; color: var(--muted); margin-top: 12px; }
</style>
</head>
<body>
  <div class="container">
    <div class="header">
      <h1>Thực đơn tuần</h1>
      <p>Tạo ngày %s</p>
    </div>
    %s
    <div class="footer">Mỗi bữa một món thịt khác nhau trong tuần. Gỏi ghép thêm món thịt, món khác ghép thêm rau.</div>
  </div>
</body>
</html>""" % (ngay_tao, "".join(day_blocks))


def main():
    parser = argparse.ArgumentParser(description="Tạo thực đơn tuần ngẫu nhiên, xuất ra thuc_don_tuan.html")
    parser.add_argument("--seed", type=int, default=None, help="Cố định seed để tái tạo lại đúng thực đơn cũ")
    args = parser.parse_args()

    thuc_don = tao_thuc_don(seed=args.seed)
    html = render_html(thuc_don)
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print("Đã tạo %s" % OUT_HTML)


if __name__ == "__main__":
    main()
