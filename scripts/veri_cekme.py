import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
import os
import re

def veriyi_kaziyarak_cek():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    
    try:
        print("İBB Sayfasına gidiliyor...")
        driver.get("https://havakalitesi.ibb.istanbul/")
        
        # Sayfanın render edilmesi için 25 saniye (Sabır testi)
        print("Sayfanın yüklenmesi bekleniyor (25 saniye)...")
        time.sleep(25)
        
        # Tüm sayfa metnini bir kerede alalım
        full_text = driver.find_element(By.TAG_NAME, "body").text
        print("Sayfa metni okundu, veri ayıklanıyor...")

        # İBB sitesindeki tipik satır yapısı: "İstasyon Adı\nAQI Değeri"
        # Bu yapıya uygun eşleşmeleri yakalayalım
        lines = full_text.split('\n')
        results = []
        
        for i in range(len(lines) - 1):
            line = lines[i].strip()
            next_line = lines[i+1].strip()
            
            # Eğer bir satır harf (istasyon) ve sonraki satır sayı (AQI) ise
            if re.match(r'^[a-zA-ZçğıöşüÇĞİÖŞÜ\s\-]+$', line) and re.match(r'^\d+$', next_line):
                # Mantıklı AQI değerleri (0-500 arası)
                if 0 <= int(next_line) <= 500:
                    results.append({"İstasyon": line, "AQI": next_line})

        if results:
            df = pd.DataFrame(results).drop_duplicates()
            if not os.path.exists('data'): os.makedirs('data')
            df.to_csv("data/istanbul_canli_hava.csv", index=False, encoding='utf-8-sig')
            
            print(f"\n--- ZAFER: {len(df)} İSTASYON BULUNDU ---")
            print(df)
        else:
            print("HATA: Metin içinde veri kalıbı bulunamadı. Lütfen sayfayı manuel kontrol et.")

    except Exception as e:
        print(f"Hata detayı: {e}")
    finally:
        driver.quit()

if __name__ == "__main__":
    veriyi_kaziyarak_cek()