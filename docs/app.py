from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

import grafikler

st.set_page_config(page_title="Swiggy Restoran Analizi", layout="wide")

KLASOR = Path(__file__).parent if "__file__" in globals() else Path(".")
CSV = KLASOR / "swiggy_temiz.csv"


@st.cache_data
def veri_yukle():
    """CSV'yi bir kez okur; sonuç önbellekte (cache) tutulur."""
    return pd.read_csv(CSV, dtype={"fiyat_sinif": str, "puan_sinif": str})


def goster(fig):
    st.pyplot(fig)
    plt.close(fig)


tum = veri_yukle()
en_az, en_cok = tum["fiyat"].min(), tum["fiyat"].max()

st.title("Swiggy Restoran Analizi")
st.caption(
    "Veri: Swiggy restoran listesi (Hindistan, 9 şehir) · "
    f"{grafikler.sayi_tr(len(tum))} restoran · fiyat aralığı ₹{en_az:.0f} - ₹{en_cok:.0f}"
)

st.sidebar.header("Filtreler")

fiyat_alt = int(tum["fiyat"].min())
fiyat_ust = int(tum["fiyat"].max())
aralik = st.sidebar.slider(
    "Fiyat aralığı (₹)", fiyat_alt, fiyat_ust, (fiyat_alt, fiyat_ust), step=50
)

sehirler = sorted(tum["sehir"].unique())
st.sidebar.caption("Şehir seçimi (çoklu seçim)")
secilen_sehirler = [s for s in sehirler if st.sidebar.checkbox(s, value=True)]

min_puan = st.sidebar.slider("Minimum puan", 2.0, 5.0, 2.0, step=0.1)

df = tum[(tum["fiyat"] >= aralik[0]) & (tum["fiyat"] <= aralik[1]) & (tum["puan"] >= min_puan)]
if secilen_sehirler:
    df = df[df["sehir"].isin(secilen_sehirler)]
else:
    df = df.iloc[0:0]

if df.empty:
    st.warning("Bu filtrelerle eşleşen restoran yok. Filtreleri gevşetin.")
    st.stop()

m = grafikler.ozet_metrikler(df)
k1, k2, k3, k4 = st.columns(4)
k1.metric("Toplam restoran", grafikler.sayi_tr(m["toplam"]))
k2.metric("En pahalı", f"₹{m['en_pahali']:.0f}")
k3.metric("Ortalama fiyat", f"₹{m['ort_fiyat']:.0f}")
k4.metric("Ortalama puan", f"{m['ort_puan']:.2f}")
st.caption(f"En pahalı restoran: {m['en_pahali_yer']}")

sek1, sek2, sek3 = st.tabs(["Şehirler ve fiyat", "Dağılımlar", "Bölgeler, mutfak ve tablo"])

with sek1:
    goster(grafikler.grafik_sehir(df))
    goster(grafikler.grafik_fiyat_sinif(df))

with sek2:
    sol, sag = st.columns(2)
    with sol:
        goster(grafikler.grafik_fiyat_dagilim(df))
    with sag:
        goster(grafikler.grafik_fiyat_puan(df))
    goster(grafikler.grafik_teslimat_fiyat(df))

with sek3:
    st.subheader("Bölgeler ve mutfaklar")
    sol, sag = st.columns(2)
    with sol:
        goster(grafikler.grafik_bolgeler(df))
    with sag:
        goster(grafikler.grafik_mutfaklar(df))

    st.subheader("Bölge özeti")
    bolge_ozet = (
        df.groupby("bolge")
        .agg(restoran_sayisi=("id", "count"), ort_fiyat=("fiyat", "mean"),
             ort_puan=("puan", "mean"), ort_teslimat_dk=("teslimat_dk", "mean"))
        .round(2)
        .sort_values("restoran_sayisi", ascending=False)
    )
    st.dataframe(bolge_ozet, height=320)

    st.subheader("Puanı en yüksek restoranlar")
    st.dataframe(
        df.nlargest(20, ["puan", "oy_sayisi"])[
            ["restoran", "sehir", "bolge", "fiyat", "puan", "oy_sayisi", "teslimat_dk"]
        ]
    )

st.divider()
st.caption(
    "Eğitim amaçlı bir uygulamadır; resmî kaynak değildir. "
    "Veri tek seferlik CSV anlık görüntüsüdür, canlı restoran fiyatı göstermez."
)
