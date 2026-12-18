"""
Telco Customer Churn - 04: Sınıflandırma Modellerinin Kurulması ve Karşılaştırılması
Modeller: Logistic Regression, Decision Tree, Random Forest
"""

from pathlib import Path
import pandas as pd
import sklearn

selection = sklearn.model_selection
import selection
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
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

# 1. Temiz veriyi proje kök dizininden yükle
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT_DIR / "data" / "telco_clean.csv"
df = pd.read_csv(DATA_PATH)

# 2. Özellikler (X) ve Hedef Değişkeni (y) ayır
X = df.drop(columns=["Churn"])
y = df["Churn"]

# 3. Eğitim (%80) ve Test (%20) olarak ayır (Churn oranını koruyarak)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# 4. Sütun tiplerini belirle
sayisal_sutunlar = ["tenure", "MonthlyCharges", "TotalCharges"]
kategorik_sutunlar = X.select_dtypes(include=["object", "string"]).columns.tolist()

# 5. Ön işleme boru hattı (Scaling + One-Hot Encoding)
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), sayisal_sutunlar),
        ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), kategorik_sutunlar),
    ],
    remainder="passthrough"  # SeniorCitizen (zaten 0/1) olduğu gibi geçer
)

# 6. Yarıştıracağımız modeller
modeller = {
    "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
    "Decision Tree (max_depth=5)": DecisionTreeClassifier(max_depth=5, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42)
}

sonuclar = []

print("=" * 75)
print("MODEL KARŞILAŞTIRMA SONUÇLARI (TEST SETİ - %20)")
print("=" * 75)

for ad, model in modeller.items():
    pipe = Pipeline(steps=[
        ("prep", preprocessor),
        ("clf", model)
    ])

    # Modeli eğit
    pipe.fit(X_train, y_train)

    # Test seti üzerinde tahmin yap
    y_pred = pipe.predict(X_test)
    y_prob = pipe.predict_proba(X_test)[:, 1]

    # Metrikleri hesapla
    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred)
    rec = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    auc = roc_auc_score(y_test, y_prob)

    sonuclar.append({
        "Model": ad,
        "Accuracy": round(acc, 4),
        "Precision": round(prec, 4),
        "Recall": round(rec, 4),
        "F1-Score": round(f1, 4),
        "ROC-AUC": round(auc, 4)
    })

    # Karmaşıklık Matrisi (Confusion Matrix)
    cm = confusion_matrix(y_test, y_pred)
    print(f"\n--- {ad} ---")
    print(f"Doğru Kalan (TN): {cm[0, 0]} | Yanlış Alarm (FP): {cm[0, 1]}")
    print(f"Kaçırılan Ayrılan (FN): {cm[1, 0]} | Doğru Yakalanan Ayrılan (TP): {cm[1, 1]}")

# 7. Özet karşılaştırma tablosu
sonuc_df = pd.DataFrame(sonuclar).sort_values(by="F1-Score", ascending=False)
print("\n" + "=" * 75)
print("ÖZET PERFORMANS TABLOSU (F1-Score'a Göre Sıralı)")
print("=" * 75)
print(sonuc_df.to_string(index=False))