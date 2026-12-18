# 02 — Keşifsel Veri Analizi (EDA) ve Görsel Bulgular Raporu

**İlgili Betikler:** `src/03_eda_analysis.py`, `src/03b_eda_visuals.py`  
**Girdi Verisi:** `data/telco_clean.csv`  
**Üretilen Görseller:** `reports/figures/01_...` – `04_...`

---

## 1. Sayısal Değişkenlerin Churn Durumuna Göre Karşılaştırması

| Churn Durumu | Ort. `tenure` (Ay) | Medyan `tenure` (Ay) | Ort. `MonthlyCharges` ($) | Medyan `MonthlyCharges` ($) | Ort. `TotalCharges` ($) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **0 (Kalan)** | 37.57 | 38.0 | 61.27 | 64.43 | 2,549.91 |
| **1 (Ayrılan)** | **17.98** | **10.0** | **74.44** | **79.65** | 1,531.80 |

* **Temel Bulgu:** Ayrılan müşteriler şirkette çok daha kısa süre kalmış (medyan **10 ay** vs. **38 ay**) ve aylık ortalama **13.17$ daha yüksek fatura** ödemiştir.

---

## 2. Kategorik Değişkenlere Göre Ayrılma (Churn) Oranları

* **En Güçlü Churn Tetikleyicileri:** Elektronik çekle ödeme (**%45.29**), Aylık sözleşme (**%42.71**), Fiber optik internet (**%41.89**) ve 65+ yaş grubu (**%41.68**).
* **Koruyucu Faktörler:** 2 yıllık sözleşme (**%2.83**), otomatik ödeme talimatları (**%15.24 – %16.71**), Online Güvenlik (**%14.61**) ve Teknik Destek (**%15.17**) kullanımı.

---

## 3. Görsel Analizler

### 3.1. Sözleşme Tipine Göre Ayrılma Oranı
![Sözleşme Tipine Göre Ayrılma Oranı](reports/figures/01_churn_by_contract.png)
* Aylık sözleşmelilerde ayrılma oranı **%42.7** ile zirvededir. 1 yıllık sözleşmede **%11.3**'e, 2 yıllık sözleşmede ise **%2.8**'e düşmektedir.

### 3.2. Ödeme Yöntemine Göre Ayrılma Oranı
![Ödeme Yöntemine Göre Ayrılma Oranı](reports/figures/02_churn_by_payment_method.png)
* Elektronik çek (`Electronic check`) kullananların neredeyse yarısı (**%45.3**) ayrılırken, otomatik banka veya kredi kartı ödemesi olanlarda kayıp oranı **%15–17** bandında kalmaktadır.

### 3.3. Kalma Süresi (`tenure`) Dağılımı
![Kalma Süresine Göre Müşteri Yoğunluğu](reports/figures/03_tenure_distribution_by_churn.png)
* Ayrılan müşterilerin yoğunluğu (kırmızı eğri) **ilk 1–12 ay** arasında keskin bir tepe yapmaktadır. İlk yılını atlatan müşterilerde sadakat hızla artmaktadır.

### 3.4. Aylık Fatura (`MonthlyCharges`) Dağılımı
![Aylık Fatura Tutarına Göre Müşteri Yoğunluğu](reports/figures/04_monthly_charges_distribution_by_churn.png)
* Ayrılan müşteriler özellikle **70$ – 100$** aylık fatura bandında yoğunlaşmaktadır. Düşük faturalı (20$ – 30$) paketlerde ayrılma oldukça düşüktür.

---

## 4. Yüksek Riskli Müşteri Profili Özeti

> **Kritik Profil:** İlk yılında olan, aylık sözleşmeli, 70$+ faturalı fiber optik internet kullanan, elektronik çekle ödeme yapan ve teknik destek/güvenlik paketi bulunmayan müşteriler en yüksek kayıp riskini taşımaktadır.
