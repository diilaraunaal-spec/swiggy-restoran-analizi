"""Rapor grafikleri: her fonksiyon bir Matplotlib Figure döndürür."""
import matplotlib.pyplot as plt

import mutfak_dagilimi

LACIVERT, SARI, ACIK_MAVI = "#1B4181", "#FFB800", "#8FADE0"


def sayi_tr(n):
    """12345 -> '12.345' (Türkçe binlik ayracı)."""
    return f"{n:,}".replace(",", ".")


def ozet_metrikler(df):
    """Rapor ve uygulama kartlarında gösterilen özet sayılar."""
    en_pahali = df.loc[df["fiyat"].idxmax()]
    return {
        "toplam": len(df),
        "en_pahali": en_pahali["fiyat"],
        "en_pahali_yer": f'{en_pahali["restoran"]} · {en_pahali["sehir"]}',
        "ort_fiyat": df["fiyat"].mean(),
        "ort_puan": df["puan"].mean(),
        "ort_teslimat": df["teslimat_dk"].mean(),
    }


def grafik_sehir(df):
    """Şehirlere göre restoran sayısı (en kalabalık şehir önce)."""
    sayim = df["sehir"].value_counts()
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(sayim.index, sayim.values, color=LACIVERT)
    for x, y in enumerate(sayim.values):
        ax.text(x, y, str(y), ha="center", va="bottom", fontsize=8)
    ax.set_title("Şehirlere Göre Restoran Sayısı")
    ax.set_xlabel("Şehir")
    ax.set_ylabel("Restoran sayısı")
    ax.tick_params(axis="x", rotation=45)
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return fig


def grafik_fiyat_dagilim(df):
    """Fiyat dağılımı; sağa çarpık, büyük çoğunluk 250-400 bandında."""
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(df["fiyat"], bins=20, color=LACIVERT, edgecolor="white")
    ax.set_title("Fiyat Dağılımı")
    ax.set_xlabel("Ortalama fiyat (₹)")
    ax.set_ylabel("Restoran sayısı")
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return fig


def grafik_fiyat_puan(df):
    """Fiyat - puan ilişkisi: fiyat artıyor ama puan artmıyor."""
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(df["fiyat"], df["puan"], s=8, alpha=0.3, color=LACIVERT)
    katsayi = df["fiyat"].corr(df["puan"])
    ax.set_title(f"Fiyat ve Puan (korelasyon: {katsayi:.2f})")
    ax.set_xlabel("Ortalama fiyat (₹)")
    ax.set_ylabel("Ortalama puan")
    ax.grid(alpha=0.3)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return fig


def grafik_teslimat_fiyat(df):
    """Teslimat süresi - fiyat ilişkisi (iki sayısal değişken)."""
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(df["teslimat_dk"], df["fiyat"], s=8, alpha=0.3, color=LACIVERT)
    katsayi = df["teslimat_dk"].corr(df["fiyat"])
    ax.set_title(f"Teslimat Süresi ve Fiyat (korelasyon: {katsayi:.2f})")
    ax.set_xlabel("Teslimat süresi (dakika)")
    ax.set_ylabel("Ortalama fiyat (₹)")
    ax.grid(alpha=0.3)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return fig


def grafik_fiyat_sinif(df):
    """Fiyat sınıflarına göre restoran sayısı (sıralı çubuk)."""
    siniflar = ["50-149", "150-249", "250-399", "400+"]
    sayim = df["fiyat_sinif"].value_counts().reindex(siniflar, fill_value=0)
    renkler = [ACIK_MAVI, ACIK_MAVI, LACIVERT, SARI]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(sayim.index, sayim.values, color=renkler)
    for x, y in enumerate(sayim.values):
        ax.text(x, y, str(y), ha="center", va="bottom", fontsize=8)
    ax.set_title("Fiyat Sınıflarına Göre Restoran Sayısı")
    ax.set_xlabel("Fiyat sınıfı (₹)")
    ax.set_ylabel("Restoran sayısı")
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return fig


def grafik_bolgeler(df, n=10):
    """En çok restoran barındıran n bölge (yatay çubuk)."""
    en_cok = df["bolge"].value_counts().head(n).sort_values()
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.barh(en_cok.index, en_cok.values, color=LACIVERT)
    ax.set_title(f"En Çok Restoran Bulunan {n} Bölge")
    ax.set_xlabel("Restoran sayısı")
    ax.grid(axis="x", alpha=0.3)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return fig


def grafik_mutfaklar(df, n=15):
    """En yaygın n mutfak; birleşik metin tekil mutfaklara açılarak sayılır."""
    tek = mutfak_dagilimi.tekil_mutfaklar(df)
    en_cok = tek["mutfak"].value_counts().head(n).sort_values()
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.barh(en_cok.index, en_cok.values, color=LACIVERT)
    ax.set_title(f"En Yaygın {n} Mutfak")
    ax.set_xlabel("Restoran sayısı")
    ax.grid(axis="x", alpha=0.3)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return fig
