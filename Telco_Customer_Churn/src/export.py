"""
Telco Customer Churn - Temiz Veriyi Biçimlendirilmiş Excel'e Aktarma
Çıktı: reports/telco_clean_formatted.xlsx
"""

import os
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# 1. Temizlenmiş veriyi oku
INPUT_PATH = os.path.join("../data", "telco_clean.csv")
OUTPUT_DIR = "reports"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "telco_clean_formatted.xlsx")

os.makedirs(OUTPUT_DIR, exist_ok=True)
df = pd.read_csv(INPUT_PATH)

# 2. Veriyi ham Excel olarak yaz
df.to_excel(OUTPUT_PATH, index=False, sheet_name="Telco_Clean_Data")

# 3. Openpyxl ile açıp görsel biçimlendirme uygula
wb = load_workbook(OUTPUT_PATH)
ws = wb["Telco_Clean_Data"]

# Renk ve stil tanımları
header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")  # Koyu lacivert başlık
zebra_fill = PatternFill(start_color="F2F6FA", end_color="F2F6FA", fill_type="solid")   # Açık mavi-gri satır
header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
cell_font = Font(name="Calibri", size=10, color="1A1A1A")

thin_side = Side(style="thin", color="D9D9D9")
cell_border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)

# Hizalama ayarları
header_align = Alignment(horizontal="center", vertical="center", wrap_text=False)
left_align = Alignment(horizontal="left", vertical="center")
center_align = Alignment(horizontal="center", vertical="center")
right_align = Alignment(horizontal="right", vertical="center")

# Sayısal ve ortalanacak sütunları belirle
para_sutunlari = {"MonthlyCharges", "TotalCharges"}
orta_sutunlar = {"SeniorCitizen", "tenure", "Churn"}

# 4. Başlık satırını biçimlendir
ws.row_dimensions[1].height = 28
for col_idx in range(1, ws.max_column + 1):
    cell = ws.cell(row=1, column=col_idx)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = header_align
    cell.border = cell_border

# 5. Veri satırlarını biçimlendir ve sütunlara göre hizala
col_names = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]

for row_idx in range(2, ws.max_row + 1):
    ws.row_dimensions[row_idx].height = 20
    is_even = (row_idx % 2 == 0)

    for col_idx, col_name in enumerate(col_names, start=1):
        cell = ws.cell(row=row_idx, column=col_idx)
        cell.font = cell_font
        cell.border = cell_border

        if is_even:
            cell.fill = zebra_fill

        if col_name in para_sutunlari:
            cell.alignment = right_align
            cell.number_format = "#,##0.00"
        elif col_name in orta_sutunlar:
            cell.alignment = center_align
        else:
            cell.alignment = left_align

# 6. Sütun genişliklerini içeriğe ve başlığa göre otomatik ayarla (taşma olmaz)
for col_idx, col_name in enumerate(col_names, start=1):
    col_letter = get_column_letter(col_idx)
    max_data_len = df[col_name].astype(str).map(len).max()
    best_width = max(len(str(col_name)), int(max_data_len)) + 5
    ws.column_dimensions[col_letter].width = best_width

# 7. Üst başlık satırını sabitle ve tüm sütunlara filtre ekle
ws.freeze_panes = "A2"
ws.auto_filter.ref = ws.dimensions

# 8. Kaydet
wb.save(OUTPUT_PATH)
print(f"Excel dosyası başarıyla oluşturuldu: {os.path.abspath(OUTPUT_PATH)}")