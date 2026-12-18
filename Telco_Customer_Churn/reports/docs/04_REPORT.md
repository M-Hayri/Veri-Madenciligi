# 04 — Müşteri Segmentasyonu (Denetimsiz Öğrenme — K-Means) Raporu

**İlgili Betik:** `src/06_clustering.py`  
**Girdi Verisi:** `data/telco_clean.csv`  
**Üretilen Görseller:** `reports/figures/06_kmeans_elbow_silhouette.png`, `reports/figures/07_customer_segments.png`

---

## 1. Amaç ve Metodoloji

Bu aşamada hedef değişken olan **`Churn` tamamen gizlenerek**, müşterilerin yalnızca davranışsal sayısal özellikleri (**`tenure`**, **`MonthlyCharges`**, **`TotalCharges`**) üzerinden doğal gruplara ayrılması amaçlanmıştır.

* **Ölçeklendirme:** K-Means, Öklid uzaklığı tabanlı bir algoritma olduğu için tüm özellikler `StandardScaler` ile standartlaştırılmıştır.
* **Doğrulama:** Kümeler oluştuktan sonra gizlenen `Churn` etiketi yalnızca segmentlerin risk profilini yorumlamak amacıyla geri çağrılmıştır.

---

## 2. İdeal Küme Sayısının ($K$) Belirlenmesi

$K=2$ ile $K=8$ arasındaki değerler **Dirsek Yöntemi (Elbow / Inertia)** ve **Silhouette Skoru** ile değerlendirilmiştir:

| Küme Sayısı ($K$) | Inertia (WCSS) | Silhouette Skoru |
| :---: | :---: | :---: |
| 2 | 9,712.11 | 0.4797 |
| 3 | 6,186.19 | 0.4515 |
| **4 (Seçilen)** | **4,148.48** | **0.4722** |
| 5 | 3,111.40 | 0.4437 |
| 6 | 2,562.93 | 0.4397 |
| 7 | 2,204.45 | 0.4501 |
| 8 | 1,863.21 | 0.4247 |

![K-Means Elbow ve Silhouette Grafiği](Telco_Customer_Churn/reports/figures/06_kmeans_elbow_silhouette.png)

* **Neden $K=4$?** Inertia $K=2 \to 4$ arasında sert bir düşüş gösterip $K=4$'ten sonra yataylaşmaktadır. Aynı zamanda Silhouette Skoru $K=3$'teki düşüşün ardından **$K=4$'te tekrar `0.4722` zirvesine** ulaşmakta ve $K=5$'ten sonra sürekli düşmektedir.

---

## 3. $K=4$ Müşteri Segmentleri ve Persona Analizi

![K-Means Müşteri Segmentleri](Telco_Customer_Churn/reports/figures/07_customer_segments.png)

| Segment | Müşteri Personası | Müşteri Sayısı | Ort. Süre (Ay) | Ort. Aylık Fatura ($) | Ort. Toplam Ödeme ($) | Gerçek Churn Oranı (%) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **2** | **Kırmızı Alarm (Riskli Yüksek Faturalılar)** | 2,276 | 15.42 | 80.78 | 1,251.17 | **%48.24** |
| **0** | **Yeni Ekonomik Müşteriler** | 1,703 | 10.21 | 31.78 | 302.15 | **%24.66** |
| **1** | **Sadık VIP (Gelir Motoru)** | 1,904 | 59.53 | 93.31 | 5,548.65 | **%15.39** |
| **3** | **Kemik Kitle (Sadık Ekonomikler)** | 1,160 | 53.57 | 34.91 | 1,835.62 | **%5.00** |

---

## 4. Segment Bazlı İş Aksiyonları

1. **Segment 2 (Kırmızı Alarm — %48.24 Churn):** Şirketin en acil müdahale alanıdır. Neredeyse her 2 müşteriden 1'i ayrılmaktadır. 1–2 yıllık indirimli taahhüt geçişi, ücretsiz `TechSupport`/`OnlineSecurity` paketleri ve otomatik ödeme teşvikleri doğrudan bu segmente hedeflenmelidir.
2. **Segment 0 (Yeni Ekonomik — %24.66 Churn):** İlk yılını henüz doldurmamış düşük faturalı gruptur. İlk 12 ayı tamamlayanlara küçük sadakat avantajları sunularak Segment 3'e (Kemik Kitle) taşınmaları hedeflenmelidir.
3. **Segment 1 (Sadık VIP — %15.39 Churn):** Kişi başı ortalama **5.548$** toplam ödemeyle şirketin ana gelir motorudur. Bu gruptaki kayıpların maliyeti çok yüksek olduğu için özel VIP müşteri temsilcisi ve ayrıcalıklı yenileme teklifleri sunulmalıdır.
4. **Segment 3 (Kemik Kitle — %5.00 Churn):** En sadık ve düşük maliyetli gruptur. Ekstra tutundurma bütçesi harcanmadan, uygun fiyatlı çapraz satış (upsell) fırsatları değerlendirilebilir.
