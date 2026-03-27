# 🌍 İBB Hava Kalitesi ve Sağlık Risk Analizi

Bu proje, İstanbul Büyükşehir Belediyesi'nin canlı hava kalitesi verilerini (AQI) Selenium kullanarak anlık olarak çeker ve bu verileri **Moleküler Biyoloji** perspektifiyle sağlık risklerine dönüştürür.

## 🚀 Proje Amacı
İstanbul genelindeki hava kirliliği parametrelerini takip ederek, bu verilerin toplumsal sağlığa (özellikle inflamatuar yanıtlar ve kronik solunum yolu hassasiyetleri) olası etkilerini veri bilimi yöntemleriyle analiz etmek.

## 🛠️ Teknik Özellikler
- **Veri Kazıma (Scraping):** Selenium ve Regex kullanılarak İBB Harita servisinden canlı veri çekimi.
- **Veri Analizi:** Pandas kütüphanesi ile veri temizleme ve yapılandırma.
- **Görselleştirme:** Matplotlib ile oluşturulmuş, DSÖ eşik değerlerini baz alan anlık risk grafikleri.

## 🔬 Akademik Arkaplan
Bu çalışma, akademik araştırmalarımda odaklandığım **moleküler analiz** ve **epigenetik değişimler** arasındaki korelasyonu kentsel veri setleri üzerinde test etmek amacıyla geliştirilmiştir.

## 📦 Kurulum ve Çalıştırma
```bash
# Gerekli kütüphaneler
pip install selenium pandas matplotlib webdriver-manager

# Programı çalıştırma
python scripts/veri_cekme.py
python scripts/analiz_yap.py
