"""
Telco Customer Churn - 06: Müşteri Segmentasyonu (K-Means Kümeleme)
Çıktılar:
  - Terminalde K=2..8 Elbow/Silhouette tablosu ve Küme Profilleri
  - reports/figures/06_kmeans_elbow_silhouette.png
  - reports/figures/07_customer_segments.png
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# 1. Yollar ve Veri Yükleme
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT_DIR / "data" / "telco_clean.csv"
FIGURES_DIR = ROOT_DIR / "reports" / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# 2. Kümeleme için davranışsal sayısal özellikleri seç (Churn DAHİL DEĞİL!)
cluster_features = ["tenure", "MonthlyCharges", "TotalCharges"]
X_cluster = df[cluster_features].copy()

# Mesafe tabanlı algoritma olduğu için standartlaştırma şart
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_cluster)

# 3. İdeal Küme Sayısını (K) Araştır: K = 2..8
k_degerleri = range(2, 9)
inertias = []
silhouettes = []

print("=" * 65)
print("K-MEANS KÜME SAYISI (K) DEĞERLENDİRME TABLOSU")
print("=" * 65)
print(f"{'K':<5} | {'Inertia (WCSS)':<18} | {'Silhouette Skoru':<18}")
print("-" * 65)

for k in k_degerleri:
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(X_scaled)
    inertia = km.inertia_
    sil = silhouette_score(X_scaled, labels)

    inertias.append(inertia)
    silhouettes.append(sil)
    print(f"{k:<5} | {inertia:<18.2f} | {sil:<18.4f}")

# 4. Elbow (Dirsek) ve Silhouette Grafiğini Kaydet
sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

axes[0].plot(k_degerleri, inertias, marker="o", linewidth=2, color="#1f4e78")
axes[0].set_title("Dirsek Yöntemi (Elbow - Inertia)", fontweight="bold")
axes[0].set_xlabel("Küme Sayısı (K)")
axes[0].set_ylabel("Inertia (Küme İçi Hata Kareler Toplamı)")

axes[1].plot(k_degerleri, silhouettes, marker="s", linewidth=2, color="#d9534f")
axes[1].set_title("Silhouette Skoru (Yüksek = Daha Ayrışık Kümeler)", fontweight="bold")
axes[1].set_xlabel("Küme Sayısı (K)")
axes[1].set_ylabel("Silhouette Skoru")

plt.tight_layout()
elbow_path = FIGURES_DIR / "06_kmeans_elbow_silhouette.png"
plt.savefig(elbow_path, dpi=150, bbox_inches="tight")
plt.close()

# 5. K=4 ile Müşteri Segmentlerini Oluştur ve Profilleri İncele
SECILEN_K = 4
kmeans_final = KMeans(n_clusters=SECILEN_K, random_state=42, n_init=10)
df["Segment"] = kmeans_final.fit_predict(X_scaled)

# Gizlenen Churn etiketini şimdi sadece profili yorumlamak için geri çağırıyoruz
profil = df.groupby("Segment").agg(
    Musteri_Sayisi=("tenure", "count"),
    Ort_Tenure_Ay=("tenure", "mean"),
    Ort_Aylik_Fatura=("MonthlyCharges", "mean"),
    Ort_Toplam_Odeme=("TotalCharges", "mean"),
    Churn_Orani_Yuzde=("Churn", lambda x: x.mean() * 100)
).round(2).sort_values(by="Churn_Orani_Yuzde", ascending=False)

print("\n" + "=" * 75)
print(f"K={SECILEN_K} MÜŞTERİ SEGMENT PROFİLLERİ (Churn Oranına Göre Sıralı)")
print("=" * 75)
print(profil.to_string())

# 6. Segmentlerin 2D Dağılım Grafiği (tenure vs MonthlyCharges)
plt.figure(figsize=(9, 6))
sns.scatterplot(
    data=df,
    x="tenure",
    y="MonthlyCharges",
    hue="Segment",
    palette="Set1",
    alpha=0.65,
    s=35
)
plt.title(f"K-Means Müşteri Segmentleri (K={SECILEN_K})", fontsize=13, fontweight="bold")
plt.xlabel("Şirkette Kalma Süresi (tenure - Ay)")
plt.ylabel("Aylık Fatura ($)")
plt.legend(title="Segment")
plt.tight_layout()

seg_path = FIGURES_DIR / "07_customer_segments.png"
plt.savefig(seg_path, dpi=150, bbox_inches="tight")
plt.close()

print(f"\nGrafikler kaydedildi:\n - {elbow_path}\n - {seg_path}")