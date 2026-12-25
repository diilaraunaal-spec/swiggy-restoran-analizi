# Swiggy Restoran Analizi

Hindistan'daki 9 şehirden 8.680 Swiggy restoran kaydını pandas ve Matplotlib ile analiz eden, Streamlit ile filtrelenebilen ve GitHub Pages'te statik olarak yayınlanan eğitim amaçlı bir uygulama.

## Dosyalar
- `veri.py` — ham CSV'yi okur, temizler, `swiggy_temiz.csv` olarak önbelleğe alır
- `mutfak_dagilimi.py` — birleşik mutfak metnini tekil mutfaklara açar
- `analiz_tablolari.py` — analiz tablolarını üretir ve Excel'e yazar
- `docs/grafikler.py` — yedi Matplotlib grafiği
- `docs/app.py` — Streamlit arayüzü (filtreler, metrikler, üç sekme)
- `docs/index.html` — stlite ile üretilen yayın sayfası

## Yayın
Uygulama GitHub Pages üzerinde `docs` klasöründen yayınlanır.
