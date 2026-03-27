import pandas as pd
import matplotlib.pyplot as plt
import os

# Veriyi oku
try:
    df = pd.read_csv("data/istanbul_canli_hava.csv")
    df['AQI'] = pd.to_numeric(df['AQI'])
    
    # Renk paleti (Düşük AQI Yeşil, Yüksek AQI Kırmızı)
    colors = ['#2ecc71' if x <= 50 else '#f1c40f' if x <= 100 else '#e74c3c' for x in df['AQI']]

    # Grafik oluştur
    plt.figure(figsize=(12, 8))
    bars = plt.barh(df['İstasyon'], df['AQI'], color=colors)
    plt.axvline(x=50, color='gray', linestyle='--', alpha=0.5)
    plt.xlabel('Hava Kalitesi İndeksi (AQI)')
    plt.title('İstanbul Canlı Hava Kalitesi ve Sağlık Risk Analizi')
    
    # Sonuç klasörü
    if not os.path.exists('results'): os.makedirs('results')
    plt.savefig("results/hava_analizi.png", bbox_inches='tight')
    print("Grafik 'results/hava_analizi.png' olarak kaydedildi!")
    plt.show()

except Exception as e:
    print(f"Hata: {e}. Lütfen önce veri_cekme.py çalıştırdığından emin ol.")