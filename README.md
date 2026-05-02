# 🏛️ TRUVA — Üç Bin Yılın Hikâyesi

18 bölümlük interaktif sunum: Truva tarihi, mitoloji, arkeoloji + bilgelik yarışması.

## 🚀 Streamlit Cloud'a Deploy Etme

### 1. GitHub'a Yükle

```
truva_app/
├── app.py
├── truva.html
├── requirements.txt
└── .streamlit/
    └── config.toml
```

Bu 4 dosyayı (+ `.streamlit` klasörünü) bir GitHub reposuna yükle.

### 2. share.streamlit.io'da Aç

1. https://share.streamlit.io → "New app"
2. GitHub reposunu seç
3. Branch: `main`
4. Main file path: `app.py`
5. **Deploy!**

---

## 💻 Yerel Çalıştırma

```bash
pip install streamlit
cd truva_app
streamlit run app.py
```

Tarayıcıda `http://localhost:8501` açılır.

---

## ⌨️ Kontroller

| Tuş / Buton | Eylem |
|---|---|
| `←` `→` | Önceki / Sonraki bölüm |
| `Space` | Sonraki bölüm |
| `Esc` | İçindekiler menüsünü kapat |
| Sol üst ikon | İçindekiler |
| SES butonu | Atmosferik müzik |
| OYNAT | Otomatik geçiş (14 sn) |

## 📖 Bölümler

| # | Başlık |
|---|---|
| I | Bir Şehrin Yedi Adı |
| II | İki Kıtanın Düğümü |
| III | Hitit Arşivlerinde Kayıp Bir Ad |
| IV | Mykene |
| V | Hisarlık'ın Dokuz Hayatı |
| VI | Kör Şair, Sözlü Bellek |
| VII | Akhilleus'un Öfkesi |
| VIII | Altın Elma |
| IX | Kahramanlar |
| X | Sur Önünde İki Adam |
| XI | Tahta Atın İçindekiler |
| XII | Bir Gece, Bir Şehir |
| XIII | Yangından Roma'ya |
| XIV | Tarihçi Olmayan Dahi |
| XV | Manyetik Görüş |
| XVI | Ölümsüz Şan |
| XVII | 🏆 Bilgelik Yarışması |
| XVIII | Teşekkürler |
