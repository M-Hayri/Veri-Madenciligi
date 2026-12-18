"""
Telco Customer Churn - 01: Veri Temizleme
Not: Bu aşamada alınan kararların gerekçeleri için 'VERI_ANALIZ_RAPORU.md' dosyasına bakınız.
"""

import os
import pandas as pd
import kagglehub

# 1. Ham veriyi yükle
path = kagglehub.dataset_download("blastchar/telco-customer-churn")
csv_path = os.path.join(path, "WA_Fn-UseC_-Telco-Customer-Churn.csv")
df = pd.read_csv(csv_path)

# 2. İşe yaramayan kimlik sütununu çıkar
df.drop(columns=['customerID'], inplace=True)

# 3. TotalCharges sütununu sayısala çevir ve tenure=0 olan 11 eksik değeri 0 ile doldur
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df['TotalCharges'] = df['TotalCharges'].fillna(0)

# 4. Tekrarlayan kategorileri sadeleştir
df.replace({'No internet service': 'No', 'No phone service': 'No'}, inplace=True)

# 5. Hedef değişkeni (Churn) 0 ve 1 olarak kodla (Modeller için hazırlık)
df['Churn'] = df['Churn'].map({'No': 0, 'Yes': 1})

# 6. Temizlenmiş veriyi data/ klasörüne kaydet
os.makedirs("../data", exist_ok=True)
output_path = os.path.join("../data", "telco_clean.csv")
df.to_csv(output_path, index=False)

print(f"Temizleme tamamlandı! Yeni boyut: {df.shape}")
print(f"Kalan eksik veri sayısı: {df.isnull().sum().sum()}")
print(f"Dosya kaydedildi: {output_path}")