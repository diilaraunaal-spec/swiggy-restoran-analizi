"""Birleşik mutfak metnini tekil mutfaklara açar."""
import pandas as pd


def tekil_mutfaklar(df):
    """'Biryani,Chinese' -> iki satır. Her satır bir restoran-mutfak çiftidir."""
    parcalar = []
    for mutfaklar, grup in df.groupby("mutfak"):
        for ad in str(mutfaklar).split(","):
            ad = ad.strip()
            if ad:
                kopya = grup.copy()
                kopya["mutfak"] = ad
                parcalar.append(kopya)
    if not parcalar:
        return df.iloc[0:0].copy()
    return pd.concat(parcalar, ignore_index=True)
