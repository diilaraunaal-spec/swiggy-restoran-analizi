"""Swiggy restoran verisini okur ve analize hazırlar."""
from pathlib import Path

import pandas as pd

HAM_CSV = "swiggy.csv"
TEMIZ_CSV = "swiggy_temiz.csv"

KOLONLAR = {
    "ID": "id",
    "Area": "bolge",
    "City": "sehir",
    "Restaurant": "restoran",
    "Price": "fiyat",
    "Avg ratings": "puan",
    "Total ratings": "oy_sayisi",
    "Food type": "mutfak",
    "Address": "adres",
    "Delivery time": "teslimat_dk",
}


def ham_veri(yol=HAM_CSV):
    """Ham CSV'yi okur; hiçbir satırı atmaz."""
    return pd.read_csv(yol)


def temizle(ham):
    """Ham tabloyu analize hazırlar: adlandırma, ayıklama, yeni sütunlar."""
    df = ham.rename(columns=KOLONLAR).copy()
    df["adres"] = df["adres"].fillna("Bilinmeyen")

    # Fiyatı 0 olan kayıtlar veri girişi hatası; ayrıca 2000 üzeri uç değerler
    df = df[(df["fiyat"] >= 50) & (df["fiyat"] <= 2000)].copy()

    # Mutfak metni "Biryani,Chinese,North Indian" biçiminde
    df["mutfak"] = df["mutfak"].fillna("Bilinmeyen")
    df["mutfak_sayisi"] = df["mutfak"].str.count(",") + 1
    df["ana_mutfak"] = df["mutfak"].str.split(",").str[0].str.strip()

    df["fiyat_sinif"] = pd.cut(
        df["fiyat"], bins=[50, 150, 250, 400, 2000],
        labels=["50-149", "150-249", "250-399", "400+"], right=False,
    )
    df["puan_sinif"] = pd.cut(
        df["puan"], bins=[2, 3.5, 4, 4.5, 5.01],
        labels=["< 3.5", "3.5-3.9", "4.0-4.4", "4.5+"], right=False,
    )
    return df.reset_index(drop=True)


def temiz_veri(ham_yol=HAM_CSV, temiz_yol=TEMIZ_CSV):
    """Kontrol mekanizması: temiz dosya varsa tekrar temizlemez."""
    if Path(temiz_yol).exists():
        return pd.read_csv(temiz_yol), False
    df = temizle(ham_veri(ham_yol))
    df.to_csv(temiz_yol, index=False)
    return df, True
