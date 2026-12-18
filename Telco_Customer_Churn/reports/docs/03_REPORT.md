# 03 — Sınıflandırma (Denetimli Öğrenme) ve Model İyileştirme Raporu

**İlgili Betikler:** `src/04_modeling.py`, `src/05_model_tuning.py`  
**Girdi Verisi:** `data/telco_clean.csv`  
**Üretilen Görsel:** `reports/figures/05_feature_importance.png`

---

## 1. Modelleme Metodolojisi

* **Veri Bölünmesi:** `%80 Eğitim` / `%20 Test` (`random_state=42`, `stratify=y` ile sınıf dengesi korunarak).
* **Ön İşleme Boru Hattı (`Pipeline`):** Veri sızıntısını (data leakage) önlemek amacıyla sayısal sütunlara `StandardScaler`, kategorik sütunlara `OneHotEncoder(drop="first")` sadece eğitim setinden öğrenilecek şekilde uygulanmıştır.
* **Değerlendirme Ölçütü:** Sınıf dengesizliği (%73.5 / %26.5) nedeniyle yalnızca `Accuracy` yerine **Recall**, **Precision**, **F1-Score** ve **ROC-AUC** metrikleri esas alınmıştır.

---

## 2. Aşama 1: Baseline (Başlangıç) Modelleri (`04_modeling.py`)

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC | Kaçırılan (FN) | Yakalanan (TP) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Logistic Regression** | 0.8055 | 0.6582 | **0.5561** | **0.6029** | 0.8422 | 166 | 208 |
| **Random Forest** | **0.8070** | **0.6771** | 0.5214 | 0.5891 | **0.8434** | 179 | 195 |
| **Decision Tree (`max_depth=5`)** | 0.7942 | 0.6312 | 0.5401 | 0.5821 | 0.8267 | 172 | 202 |

* **Darboğaz:** Test setindeki toplam **374 ayrılan müşterinin** en iyi baseline modelde bile **166'sı (%44.4)** kaçırılmıştır.

---

## 3. Aşama 2: Dengesizlik İyileştirmesi — `class_weight="balanced"` (`05_model_tuning.py`)

Ayrılacak bir müşteriyi kaçırmanın (FN) maliyeti yüksek olduğundan, tüm modellere **`class_weight="balanced"`** parametresi eklenerek modeller yeniden eğitilmiştir.

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC | Kaçırılan (FN) | Yakalanan (TP) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Random Forest (Balanced)** | **0.7594** | **0.5321** | 0.7754 | **0.6311** | 0.8414 | 84 | 290 |
| **Decision Tree (Balanced, d=5)** | 0.7346 | 0.5000 | **0.8075** | 0.6176 | 0.8308 | **72** | **302** |
| **Logistic Regression (Balanced)** | 0.7402 | 0.5069 | 0.7861 | 0.6164 | **0.8419** | 80 | 294 |

### İyileştirme Değerlendirmesi
* **En Dengeli Lider Model:** **Random Forest (Balanced)**, F1-Score'u `0.5891`'den **`0.6311`**'e çıkarmış; kaçırılan ayrılan müşteri sayısını **179'dan 84'e** düşürmüştür.
* **Precision–Recall Takası (Trade-off):** Recall %52–55 bandından **%77–80** bandına sıçrarken Accuracy ~%5 düşmüş ve Yanlış Alarm (FP) artmıştır. Telekom sektöründe kalacak bir müşteriye kampanya sunmanın maliyeti, ayrılacak bir müşteriyi kaybetmekten çok daha düşük olduğu için bu bilinçli ve kârlı bir optimizasyondur.

---

## 4. Özellik Önem Analizi (Feature Importance)

![Müşteri Kaybını En Çok Etkileyen Özellikler](reports/figures/05_feature_importance.png)

* **Riski En Çok Artıranlar (+ Katsayı):** `InternetService_Fiber optic` (`+1.08`), `TotalCharges` (`+0.49`), `PaymentMethod_Electronic check` (`+0.41`), `StreamingMovies_Yes` (`+0.36`), `StreamingTV_Yes` (`+0.34`).
* **Sadakati En Çok Artıranlar (- Katsayı):** `Contract_Two year` (`-1.42`), `tenure` (`-1.16`), `InternetService_No` (`-1.11`), `Contract_One year` (`-0.72`).
* **Çoklu Doğrusallık Notu:** `MonthlyCharges` katsayısının (`-0.37`) negatif çıkması, yüksek faturayı oluşturan asıl hizmetlerin (`Fiber optic`, `Streaming`) pozitif etkiyi kendi üzerlerine çekmesi ve `TotalCharges` ile oluşan çoklu doğrusallıktan kaynaklanmaktadır.