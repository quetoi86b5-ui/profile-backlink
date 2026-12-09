#!/usr/bin/env python3
"""Generate the brand info sheet (XLSX) used in Phase 0 of the profile-backlink skill.

Usage:
    python3 scripts/make_brand_sheet.py                      # blank template -> templates/brand-info-sheet.xlsx
    python3 scripts/make_brand_sheet.py -i identity.json -o Mau-Thong-Tin-Ho-So-ExampleCo.xlsx

identity.json follows templates/brand-identity.example.json; any key may be omitted.
Requires: openpyxl (pip install openpyxl).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    from openpyxl import Workbook
    from openpyxl.formatting.rule import FormulaRule
    from openpyxl.styles import Alignment, Font, PatternFill
except ImportError:  # pragma: no cover
    sys.exit("openpyxl is required: pip install openpyxl")

ROOT = Path(__file__).resolve().parent.parent

# (section title, [(key, label, max_chars or None, hint)])
SECTIONS = [
    ("1. Thông tin cơ bản / Basic info", [
        ("brand_name", "Tên thương hiệu / Brand name", None, "Tên hiển thị ngắn, dùng nhất quán"),
        ("legal_name", "Tên pháp nhân / Legal name", None, "Chép đúng giấy ĐKKD, không viết tắt"),
        ("tax_id", "Mã số thuế / Tax ID", None, "Theo giấy ĐKKD"),
        ("founding_year", "Năm thành lập / Founding year", None, "Theo giấy ĐKKD, không lấy năm ra mắt website"),
        ("industry", "Ngành nghề / Industry", None, "Ngành chính + 2-3 dịch vụ"),
        ("address_hq", "Địa chỉ trụ sở / HQ address", None, "Theo địa giới hành chính hiện hành"),
        ("address_branches", "Chi nhánh / Branches", None, "Mỗi chi nhánh một dòng; bỏ trống nếu không có"),
        ("country_city", "Quốc gia / Thành phố", None, "VD: Việt Nam / TP.HCM"),
        ("phone", "Hotline", None, "Định dạng quốc tế khi form yêu cầu: +84..."),
        ("email_public", "Email liên hệ công khai / Public email", None, "Email hiển thị trên hồ sơ"),
        ("website", "Website chính / Main website", None, "https://..."),
        ("hours", "Giờ làm việc / Opening hours", None, "VD: T2–T6 8:00–17:30"),
        ("slogan", "Slogan", 80, "Chỉ dùng nếu doanh nghiệp đã công bố"),
        ("services", "Danh sách dịch vụ / Services", None, "Phân tách bằng dấu phẩy"),
    ]),
    ("2. Bio 4 cỡ / Bios in four length tiers", [
        ("bio_micro_vi", "Bio micro (VI)", 80, "TikTok, ô slogan"),
        ("bio_micro_en", "Bio micro (EN)", 80, "TikTok, slogan fields"),
        ("bio_short_vi", "Bio ngắn (VI)", 150, "Đa số ô bio; vừa X 160, Instagram 150"),
        ("bio_short_en", "Bio short (EN)", 150, "Most bio fields"),
        ("bio_medium_vi", "Bio vừa (VI)", 300, "Ô About của diễn đàn"),
        ("bio_medium_en", "Bio medium (EN)", 300, "Forum About fields"),
        ("bio_long_vi", "Bio dài (VI)", 1000, "Trang công ty, YouTube, LinkedIn, directory"),
        ("bio_long_en", "Bio long (EN)", 1000, "Company pages, YouTube, LinkedIn, directories"),
        ("keywords", "Từ khóa mục tiêu / Target keywords", None, "2-3 từ khóa"),
    ]),
    ("3. Tài khoản & hình ảnh / Accounts & images", [
        ("username_1", "Username ưu tiên / Preferred", 15, "≤15 ký tự, không dấu"),
        ("username_2", "Username dự phòng 1 / Fallback 1", 15, ""),
        ("username_3", "Username dự phòng 2 / Fallback 2", 15, ""),
        ("registration_email", "Email đăng ký / Registration email", None, "Gmail công ty, bật xác minh 2 bước"),
        ("account_holder", "Quy ước tên chủ tài khoản / Account-holder convention", None, 'VD: First "Example", Last "Co", title "Owner"'),
        ("avatar", "Avatar", None, "Logo vuông PNG ≥ 400×400"),
        ("cover", "Ảnh bìa / Cover", None, "~1500×500"),
        ("brochure", "Brochure PDF", None, "Nếu có — dùng cho Scribd/Calameo/Flipsnack"),
    ]),
    ("4. Hồ sơ mạnh nhất để liên kết chéo / Strongest profiles for cross-linking", [
        ("strong_profile_1", "Hồ sơ 1", None, "VD: Facebook Page chính thức"),
        ("strong_profile_2", "Hồ sơ 2", None, "VD: About.me hub"),
        ("strong_profile_3", "Hồ sơ 3", None, ""),
    ]),
]

HEADER = ["Mục", "Thông tin", "Số ký tự", "Tối đa", "Gợi ý"]
BOLD = Font(bold=True)
HEAD_FILL = PatternFill("solid", fgColor="DDEBF7")
SECTION_FILL = PatternFill("solid", fgColor="F2F2F2")
WRAP = Alignment(wrap_text=True, vertical="top")


def build(identity: dict) -> Workbook:
    wb = Workbook()
    ws = wb.active
    ws.title = "Mẫu thông tin hồ sơ"
    ws.append(HEADER)
    for cell in ws[1]:
        cell.font, cell.fill = BOLD, HEAD_FILL
    info_lines: list[str] = []
    for title, fields in SECTIONS:
        ws.append([title])
        r = ws.max_row
        ws.cell(r, 1).font, ws.cell(r, 1).fill = BOLD, SECTION_FILL
        for key, label, max_chars, hint in fields:
            value = identity.get(key, "")
            ws.append([label, value, None, max_chars, hint])
            r = ws.max_row
            ws.cell(r, 3).value = f"=LEN(B{r})"
            for c in range(1, 6):
                ws.cell(r, c).alignment = WRAP
            if value:
                info_lines.append(f"{label}: {value}")
    ws.column_dimensions["A"].width = 38
    ws.column_dimensions["B"].width = 70
    ws.column_dimensions["C"].width = 10
    ws.column_dimensions["D"].width = 8
    ws.column_dimensions["E"].width = 45
    ws.freeze_panes = "A2"
    # Highlight any row whose text is longer than its cap.
    ws.conditional_formatting.add(
        f"A2:E{ws.max_row}",
        FormulaRule(formula=['AND(ISNUMBER($D2),$C2>$D2)'], fill=PatternFill("solid", fgColor="F8CBAD")),
    )

    ws2 = wb.create_sheet("Profile & Thông tin hồ sơ")
    ws2.append(["Profile", "Thông tin hồ sơ"])
    for cell in ws2[1]:
        cell.font, cell.fill = BOLD, HEAD_FILL
    if not info_lines:
        info_lines = ["(điền sau khi khóa danh tính — mỗi dòng một cặp \"trường: giá trị\", kèm cỡ bio dùng ở đâu)"]
    profiles = identity.get("profiles", [])
    for i in range(max(len(info_lines), len(profiles), 1)):
        a = profiles[i] if i < len(profiles) else ""
        b = info_lines[i] if i < len(info_lines) else ""
        ws2.append([a, b])
    ws2.column_dimensions["A"].width = 60
    ws2.column_dimensions["B"].width = 90
    for row in ws2.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = WRAP
    ws2.freeze_panes = "A2"
    return wb


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-i", "--identity", type=Path, help="identity JSON (see templates/brand-identity.example.json)")
    ap.add_argument("-o", "--output", type=Path, default=ROOT / "templates" / "brand-info-sheet.xlsx")
    args = ap.parse_args()
    identity = json.loads(args.identity.read_text(encoding="utf-8")) if args.identity else {}
    wb = build(identity)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    wb.save(args.output)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
