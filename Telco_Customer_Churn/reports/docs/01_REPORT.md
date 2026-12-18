# 01 — İlk İnceleme, Veri Temizleme ve Ön İşleme Raporu

**İlgili Betikler:** `src/upload_data.py`, `src/01_data_cleaning.py`, `src/02_export_excel.py`  
**Üretilen Çıktılar:** `data/telco_clean.csv`, `reports/telco_clean_formatted.xlsx`

---

## 1. Ham Veri Setine Genel Bakış

`upload_data.py` betiği ile yapılan ilk incelemede elde edilen yapısal özet:

* **Veri Boyutu:** `7.043` satır (müşteri) ve `21` sütun (nitelik).
* **Veri Tipleri:** `1` adet `float64`, `2` adet `int64`, `18` adet `str` (metin/kategorik).
* **Hedef Değişken (`Churn`) Dağılımı:** `No`: **%73.46**, `Yes`: **%26.54** (~3:1 sınıf dengesizliği).

### Sayısal Niteliklerin Özeti
| Nitelik | Ortalama (Mean) | Standart Sapma (Std) | Min | Medyan (%50) | Max |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`SeniorCitizen`** | 0.16 | 0.37 | 0 | 0 | 1 |
| **`tenure` (Ay)** | 32.37 | 24.56 | 0 | 29 | 72 |
| **`MonthlyCharges`** | 64.76 | 30.09 | 18.25 | 70.35 | 118.75 |

---

## 2. Tespit Edilen Veri Kalitesi Sorunları ve Uygulanan Çözümler

`src/01_data_cleaning.py` betiği ile ham veride tespit edilen sorunlar aşağıdaki şekilde giderilmiştir:

| # | Tespit Edilen Sorun | Kanıt / Gözlem | Uygulanan Çözüm |
| :-: | :--- | :--- | :--- |
| **1** | **Gizli Eksik Veri (`TotalCharges`)** | `df.info()` çıktısında eksik görünmese de sütun metin (`str`) tipindeydi; sayısala çevrilince boşluk (`" "`) içeren **11 adet `NaN`** satırı ortaya çıktı. | İncelenen 11 satırın tamamında `tenure = 0` ve `Churn = No` olduğu görüldü. Henüz ilk faturası kesilmemiş bu yeni müşterilerin toplam ödemesi **`0`** ile dolduruldu. |
| **2** | **Nitelik Fazlalığı (`customerID`)** | Her satır için benzersiz kimlik numarası içerir; örüntü taşımaz. | Ezberlemeyi (overfitting) önlemek için veri setinden çıkarıldı (Sütun sayısı `21 -> 20`). |
| **3** | **Tekrarlayan Kategorik Değerler** | `OnlineSecurity`, `TechSupport`, `MultipleLines` vb. sütunlarda `'No internet service'` ve `'No phone service'` değerleri yer alıyordu. | Bilgi tekrarını azaltmak için bu ifadeler **`'No'`** olarak sadeleştirildi. |
| **4** | **Hedef Değişken Formatı** | `Churn` sütunu metin (`Yes` / `No`) formatındaydı. | Makine öğrenmesi modelleri için ikili (binary) formata (**`No -> 0`**, **`Yes -> 1`**) dönüştürüldü. |

---

## 3. Çıktı Dosyaları

* **`data/telco_clean.csv`:** Tüm analiz ve makine öğrenmesi betiklerinin besleneceği temiz, hızlı okunabilir ana veri kaynağı.
* **`reports/telco_clean_formatted.xlsx`:** `src/02_export_excel.py` ile üretilen; renkli başlıklı, sütun tipine göre hizalanmış, zebra satırlı ve filtreli görsel inceleme dosyası.