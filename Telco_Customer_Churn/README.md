# Data Mining Lecture Notes — Telco Customer Churn

Bu repo, veri madenciliği dersi kapsamında geliştirilen uçtan uca uygulama ve analiz notlarını içermektedir. İlk ana çalışma olarak telekomünikasyon sektöründeki müşteri kaybı (**Telco Customer Churn**) ele alınmış; ham verinin temizlenmesinden keşifsel veri analizine (EDA), **Denetimli Öğrenme (Sınıflandırma)** modellerinden **Denetimsiz Öğrenme (Kümeleme)** ile müşteri segmentasyonuna kadar tüm süreç adım adım uygulanmıştır.

---

## Proje Pipeline (İş Akışı) ve Raporlar

Proje, ham veriden iş aksiyonlarına kadar 4 ana aşamada kurgulanmıştır. Her aşamanın kodları `src/` altında, ilgili aşamanın detaylı analiz ve çıktı raporu ise `reports/` altında yer almaktadır:

| Aşama | Amaç | İlgili Python Betikleri | Çıktı Raporu |
| :---: | :--- | :--- | :--- |
| **1** | **İlk İnceleme ve Veri Temizleme** | `src/upload_data.py`, `src/01_data_cleaning.py`, `src/02_export_excel.py` | [01 — Veri Temizleme ve Ön İşleme Raporu](reports/01_veri_temizleme_raporu.md) |
| **2** | **Keşifsel Veri Analizi (EDA) ve Görselleştirme** | `src/03_eda_analysis.py`, `src/03b_eda_visuals.py` | [02 — Keşifsel Veri Analizi (EDA) Raporu](reports/02_eda_raporu.md) |
| **3** | **Sınıflandırma (Denetimli Öğrenme) ve İyileştirme** | `src/04_modeling.py`, `src/05_model_tuning.py` | [03 — Sınıflandırma Modelleme Raporu](reports/03_siniflandirma_modelleme_raporu.md) |
| **4** | **Müşteri Segmentasyonu (Denetimsiz Öğrenme — K-Means)** | `src/06_clustering.py` | [04 — Kümeleme ve Segmentasyon Raporu](reports/04_kumeleme_segmentasyon_raporu.md) |

---

## Veri Seti ve Sütun Sözlüğü

Veri seti Kaggle üzerindeki **Telco Customer Churn** (`blastchar/telco-customer-churn`) kaynağından alınmıştır. Ham veri **7.043 müşteri** ve **21 sütundan** oluşmaktadır (`Churn` oranı: **%26.54**).

| Kategori | Sütunlar | Açıklama |
| :--- | :--- | :--- |
| **Kimlik** | `customerID` | Benzersiz müşteri numarası *(modelleme öncesi çıkarıldı)*. |
| **Demografik** | `gender`, `SeniorCitizen`, `Partner`, `Dependents` | Cinsiyet, 65+ yaş durumu (`0`/`1`), eş ve bakmakla yükümlü olunan kişi bilgisi. |
| **Hesap & Sözleşme** | `tenure`, `Contract`, `PaperlessBilling`, `PaymentMethod` | Şirkette kalma süresi (ay), sözleşme tipi (Aylık/1 Yıl/2 Yıl), e-fatura ve ödeme yöntemi. |
| **Finansal** | `MonthlyCharges`, `TotalCharges` | Aylık fatura tutarı ($) ve müşterinin bugüne kadar ödediği toplam tutar ($). |
| **Hizmetler** | `PhoneService`, `MultipleLines`, `InternetService`, `OnlineSecurity`, `OnlineBackup`, `DeviceProtection`, `TechSupport`, `StreamingTV`, `StreamingMovies` | Telefon, internet (DSL / Fiber optic / Yok) ve ek dijital güvenlik/yayın paketleri. |
| **Hedef Değişken** | `Churn` | Müşterinin son ay şirketten ayrılıp ayrılmadığı (`No -> 0`, `Yes -> 1`). |

---

## Proje Klasör Yapısı

```text
Data_Mining_Lecture_Notes/
├── data/
│   ├── WA_Fn-UseC_-Telco-Customer-Churn.csv   # Ham veri seti
│   └── telco_clean.csv                        # Temizlenmiş analiz/modelleme verisi
├── reports/
│   ├── figures/                               # Tüm EDA, modelleme ve kümeleme grafikleri (.png)
│   ├── telco_clean_formatted.xlsx             # Biçimlendirilmiş inceleme Excel dosyası
│   ├── 01_veri_temizleme_raporu.md
│   ├── 02_eda_raporu.md
│   ├── 03_siniflandirma_modelleme_raporu.md
│   └── 04_kumeleme_segmentasyon_raporu.md
├── src/
│   ├── upload_data.py
│   ├── 01_data_cleaning.py
│   ├── 02_export_excel.py
│   ├── 03_eda_analysis.py
│   ├── 03b_eda_visuals.py
│   ├── 04_modeling.py
│   ├── 05_model_tuning.py
│   └── 06_clustering.py
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Kurulum ve Çalıştırma

Projeyi klonladıktan sonra gerekli tüm kütüphaneleri `requirements.txt` üzerinden tek komutla kurabilirsiniz:

```bash
# 1. Gerekli kütüphaneleri kurun
pip install -r requirements.txt

# 2. Pipeline'ı sırasıyla çalıştırın
python src/01_data_cleaning.py
python src/02_export_excel.py
python src/03_eda_analysis.py
python src/03b_eda_visuals.py
python src/04_modeling.py
python src/05_model_tuning.py
python src/06_clustering.py
```

---

## Öne Çıkan Proje Sonuçları

* **En Güçlü Kayıp Sinyalleri:** Elektronik çekle ödeme (**%45.3**), aylık sözleşme (**%42.7**) ve Fiber optik internet (**%41.9**).
* **En İyi Sınıflandırma Modeli:** `class_weight="balanced"` ile optimize edilen **Random Forest (Balanced)** modeli (**F1-Score: `0.6311`**, **Recall: `%77.54`**) ile kaçırılan ayrılan müşteri sayısını yarıdan fazla azaltmıştır (`179 -> 84`).
* **Doğal Müşteri Segmentasyonu ($K=4$):** K-Means algoritması `Churn` etiketini görmeden müşterileri **%5.00** ile **%48.24** arasında ayrılma riskine sahip 4 net personaya ayırmıştır.