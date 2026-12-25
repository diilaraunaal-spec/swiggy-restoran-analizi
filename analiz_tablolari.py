"""Analiz tablolarını üretir ve Excel'e yazar."""
import pandas as pd

import mutfak_dagilimi

FIYAT_SINIFLARI = ["50-149", "150-249", "250-399", "400+"]


def tablo_olustur(df):
    """Yönergede istenen üç analiz tablosunu + üç destek tablosunu döndürür."""
    sehir = (
        df.groupby("sehir")
        .agg(restoran_sayisi=("id", "count"), ort_fiyat=("fiyat", "mean"),
             maks_fiyat=("fiyat", "max"), ort_puan=("puan", "mean"))
        .round(2)
        .sort_values("restoran_sayisi", ascending=False)
    )

    fiyat = (
        df["fiyat_sinif"].value_counts().reindex(FIYAT_SINIFLARI, fill_value=0)
        .rename("restoran_sayisi").to_frame()
    )

    bolge_sayim = df["bolge"].value_counts()
    en_cok = bolge_sayim.head(10).rename("restoran_sayisi").to_frame()
    en_az = bolge_sayim[bolge_sayim >= 10].tail(10).rename("restoran_sayisi").to_frame()

    tek = mutfak_dagilimi.tekil_mutfaklar(df)
    mutfak = tek["mutfak"].value_counts().head(15).rename("restoran_sayisi").to_frame()

    en_iyi = df.nlargest(20, ["puan", "oy_sayisi"])[
        ["restoran", "sehir", "bolge", "fiyat", "puan", "oy_sayisi", "teslimat_dk"]
    ].reset_index(drop=True)

    return {
        "sehir ozeti": sehir,
        "fiyat siniflari": fiyat,
        "en cok bolge": en_cok,
        "en az bolge": en_az,
        "mutfaklar": mutfak,
        "en iyi restoranlar": en_iyi,
    }


def excel_yaz(tablolar, yol="analiz_tablolari.xlsx"):
    """Bütün tabloları tek bir Excel dosyasına yazar."""
    with pd.ExcelWriter(yol) as yazici:
        for ad, tablo in tablolar.items():
            tablo.to_excel(yazici, sheet_name=ad[:31])
    return yol
