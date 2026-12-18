"""
Telco Customer Churn - 03b: Keşifsel Veri Analizi (EDA) Ayrı Görseller
Çıktılar: <proje_kökü>/reports/figures/ altına 4 ayrı PNG dosyası olarak kaydedilir.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Proje kök dizinini (root) otomatik bul (bu dosya src/ altında olduğu için 1 üst klasör root'tur)
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT_DIR / "data" / "telco_clean.csv"
FIGURES_DIR = ROOT_DIR / "reports" / "figures"

# Klasör yoksa oluştur
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

# 2. Veriyi yükle ve tema ayarla
df = pd.read_csv(DATA_PATH)
sns.set_theme(style="whitegrid", palette="muted")


# --- 1. GRAFİK: Sözleşme Tipine Göre Ayrılma Oranı ---
plt.figure(figsize=(8, 5))
contract_churn = df.groupby("Contract")["Churn"].mean().mul(100).sort_values(ascending=False)
ax = sns.barplot(x=contract_churn.index, y=contract_churn.values, hue=contract_churn.index, palette="Reds_r", legend=False)
plt.title("Sözleşme Tipine Göre Ayrılma Oranı (%)", fontsize=13, fontweight="bold")
plt.ylabel("Ayrılma Oranı (%)")
plt.xlabel("Sözleşme Tipi")
plt.ylim(0, contract_churn.max() + 8)
for i, v in enumerate(contract_churn.values):
    ax.text(i, v + 1.2, f"%{v:.1f}", ha="center", fontweight="bold")
plt.tight_layout()
plt.savefig(FIGURES_DIR / "01_churn_by_contract.png", dpi=150, bbox_inches="tight")
plt.close()


# --- 2. GRAFİK: Ödeme Yöntemine Göre Ayrılma Oranı ---
plt.figure(figsize=(9, 5))
pay_churn = df.groupby("PaymentMethod")["Churn"].mean().mul(100).sort_values(ascending=False)
ax = sns.barplot(y=pay_churn.index, x=pay_churn.values, hue=pay_churn.index, palette="Oranges_r", legend=False)
plt.title("Ödeme Yöntemine Göre Ayrılma Oranı (%)", fontsize=13, fontweight="bold")
plt.xlabel("Ayrılma Oranı (%)")
plt.ylabel("")
plt.xlim(0, pay_churn.max() + 8)
for i, v in enumerate(pay_churn.values):
    ax.text(v + 0.8, i, f"%{v:.1f}", va="center", fontweight="bold")
plt.tight_layout()
plt.savefig(FIGURES_DIR / "02_churn_by_payment_method.png", dpi=150, bbox_inches="tight")
plt.close()


# --- 3. GRAFİK: Kalma Süresi (tenure) Dağılımı ---
plt.figure(figsize=(8, 5))
sns.kdeplot(data=df[df["Churn"] == 0], x="tenure", fill=True, label="Kalan (0)", color="#2b7bba")
sns.kdeplot(data=df[df["Churn"] == 1], x="tenure", fill=True, label="Ayrılan (1)", color="#d9534f")
plt.title("Kalma Süresine (Ay) Göre Müşteri Yoğunluğu", fontsize=13, fontweight="bold")
plt.xlabel("Kalma Süresi (tenure - Ay)")
plt.ylabel("Yoğunluk")
plt.legend()
plt.tight_layout()
plt.savefig(FIGURES_DIR / "03_tenure_distribution_by_churn.png", dpi=150, bbox_inches="tight")
plt.close()


# --- 4. GRAFİK: Aylık Fatura (MonthlyCharges) Dağılımı ---
plt.figure(figsize=(8, 5))
sns.kdeplot(data=df[df["Churn"] == 0], x="MonthlyCharges", fill=True, label="Kalan (0)", color="#2b7bba")
sns.kdeplot(data=df[df["Churn"] == 1], x="MonthlyCharges", fill=True, label="Ayrılan (1)", color="#d9534f")
plt.title("Aylık Fatura Tutarına Göre Müşteri Yoğunluğu", fontsize=13, fontweight="bold")
plt.xlabel("Aylık Fatura ($)")
plt.ylabel("Yoğunluk")
plt.legend()
plt.tight_layout()
plt.savefig(FIGURES_DIR / "04_monthly_charges_distribution_by_churn.png", dpi=150, bbox_inches="tight")
plt.close()

print(f"4 grafik ayrı dosyalar halinde kaydedildi: {FIGURES_DIR}")