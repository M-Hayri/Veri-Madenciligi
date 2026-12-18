"""
Telco Customer Churn - Veri Yükleme ve İlk İnceleme (EDA)
Not: Bu kodun ürettiği çıktıların detaylı yorumu ve veri temizleme
kararları için proje dizinindeki 'Rapor/VERI_ANALIZ_RAPORU.md' dosyasına bakınız.
"""

import os
import pandas as pd
import kagglehub

# 1. Veri setinin yolunu al (zaten inmiş olduğu için tekrar indirmez, direkt yolu verir)
path = kagglehub.dataset_download("blastchar/telco-customer-churn")
csv_path = os.path.join(path, "WA_Fn-UseC_-Telco-Customer-Churn.csv")

# 2. Veriyi yükle
df = pd.read_csv(csv_path)

# 3. Temel inceleme
print("Boyut (Satır, Sütun):", df.shape)
print("\n--- İlk 5 Satır ---")
print(df.head())

print("\n--- Sütun Tipleri ve Eksik Veri Kontrolü ---")
df.info()

print("\n--- Sayısal Sütunların Özeti ---")
print(df.describe())

print("\n--- Hedef Değişken (Churn) Dağılımı ---")
print(df['Churn'].value_counts(normalize=True) * 100)