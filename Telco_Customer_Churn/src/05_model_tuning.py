"""
Telco Customer Churn - 05: Model İyileştirme (class_weight='balanced') ve Özellik Önem Analizi
Çıktılar:
  - Terminalde Dengeli (Balanced) Model Performans Tablosu
  - reports/figures/05_feature_importance.png
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix
)

# 1. Yollar ve Veri Yükleme
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT_DIR / "data" / "telco_clean.csv"
FIGURES_DIR = ROOT_DIR / "reports" / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)
X = df.drop(columns=["Churn"])
y = df["Churn"]

# 2. Aynı random_state=42 ile böl (baseline ile birebir adil kıyas için)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

sayisal_sutunlar = ["tenure", "MonthlyCharges", "TotalCharges"]
kategorik_sutunlar = X.select_dtypes(include=["object", "string"]).columns.tolist()

preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), sayisal_sutunlar),
        ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), kategorik_sutunlar),
    ],
    remainder="passthrough"
)

# 3. class_weight="balanced" eklenmiş modeller
modeller = {
    "Logistic Regression (Balanced)": LogisticRegression(
        max_iter=1000, class_weight="balanced", random_state=42
    ),
    "Decision Tree (Balanced, d=5)": DecisionTreeClassifier(
        max_depth=5, class_weight="balanced", random_state=42
    ),
    "Random Forest (Balanced)": RandomForestClassifier(
        n_estimators=200, max_depth=10, class_weight="balanced", random_state=42
    )
}

sonuclar = []
egitilmis_modeller = {}

print("=" * 78)
print("DENGELİ (CLASS_WEIGHT='BALANCED') MODEL SONUÇLARI (TEST SETİ - %20)")
print("=" * 78)

for ad, model in modeller.items():
    pipe = Pipeline(steps=[
        ("prep", preprocessor),
        ("clf", model)
    ])
    pipe.fit(X_train, y_train)
    egitilmis_modeller[ad] = pipe

    y_pred = pipe.predict(X_test)
    y_prob = pipe.predict_proba(X_test)[:, 1]

    sonuclar.append({
        "Model": ad,
        "Accuracy": round(accuracy_score(y_test, y_pred), 4),
        "Precision": round(precision_score(y_test, y_pred), 4),
        "Recall": round(recall_score(y_test, y_pred), 4),
        "F1-Score": round(f1_score(y_test, y_pred), 4),
        "ROC-AUC": round(roc_auc_score(y_test, y_prob), 4)
    })

    cm = confusion_matrix(y_test, y_pred)
    print(f"\n--- {ad} ---")
    print(f"Doğru Kalan (TN): {cm[0, 0]} | Yanlış Alarm (FP): {cm[0, 1]}")
    print(f"Kaçırılan Ayrılan (FN): {cm[1, 0]} | Doğru Yakalanan Ayrılan (TP): {cm[1, 1]}")

sonuc_df = pd.DataFrame(sonuclar).sort_values(by="F1-Score", ascending=False)
print("\n" + "=" * 78)
print("ÖZET PERFORMANS TABLOSU (F1-Score'a Göre Sıralı)")
print("=" * 78)
print(sonuc_df.to_string(index=False))

# 4. Özellik Önem Analizi (Logistic Regression Katsayıları)
log_pipe = egitilmis_modeller["Logistic Regression (Balanced)"]
ozellik_isimleri = log_pipe.named_steps["prep"].get_feature_names_out()
# Sütun isimlerindeki 'num__', 'cat__', 'remainder__' öneklerini temizle
temiz_isimler = [isim.split("__")[-1] for isim in ozellik_isimleri]
katsayilar = log_pipe.named_steps["clf"].coef_[0]

onem_df = pd.DataFrame({
    "Ozellik": temiz_isimler,
    "Katsayi": katsayilar
}).sort_values(by="Katsayi", ascending=False)

print("\n" + "=" * 78)
print("AYRILMAYI (CHURN) EN ÇOK ARTIRAN 5 ÖZELLİK (Pozitif Katsayı)")
print("=" * 78)
print(onem_df.head(5).to_string(index=False))

print("\n" + "=" * 78)
print("AYRILMAYI (CHURN) EN ÇOK ENGELLEYEN 5 ÖZELLİK (Negatif Katsayı)")
print("=" * 78)
print(onem_df.tail(5).sort_values(by="Katsayi").to_string(index=False))

# 5. En Etkili 12 Özelliği Görselleştir ve Kaydet
en_etkili = pd.concat([onem_df.head(6), onem_df.tail(6)]).sort_values(by="Katsayi")

plt.figure(figsize=(10, 6))
renkler = ["#2b7bba" if val < 0 else "#d9534f" for val in en_etkili["Katsayi"]]
sns.barplot(x=en_etkili["Katsayi"], y=en_etkili["Ozellik"], hue=en_etkili["Ozellik"], palette=renkler, legend=False)
plt.axvline(0, color="black", linewidth=1)
plt.title("Müşteri Kaybını (Churn) En Çok Etkileyen Özellikler\n(Kırmızı: Riski Artırır | Mavi: Sadakati Artırır)", fontsize=12, fontweight="bold")
plt.xlabel("Lojistik Regresyon Katsayısı (Etki Yönü ve Gücü)")
plt.ylabel("")
plt.tight_layout()

fig_path = FIGURES_DIR / "05_feature_importance.png"
plt.savefig(fig_path, dpi=150, bbox_inches="tight")
plt.close()
print(f"\nÖzellik önem grafiği kaydedildi: {fig_path}")