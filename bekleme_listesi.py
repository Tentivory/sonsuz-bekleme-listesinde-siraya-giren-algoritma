#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sonsuz Bekleme Listesinde Sıraya Giren Algoritma
Gerçekten çalışır. Gerçekten bekletir. Ciddi bir yazılımdır.
"""

import time
import random
import sys

def sonsuz_bekleme(isim):
    print(f"\nSayın {isim}, bekleme listesine kaydınız yapıldı.")
    print("Sıra numaranız: SONSUZ")
    print("Tahmini bekleme süresi: Ebediyet + 5 dakika")
    
    bekleme = 1
    deneme = 0
    
    while True:
        deneme += 1
        print(f"\n[Deneme #{deneme}] Sıranız kontrol ediliyor...")
        time.sleep(bekleme)
        
        # Bürokratik engeller
        engeller = [
            "Formunuzun bir köşesi eksik.",
            "İmzanız yeterli damga içermiyor.",
            "Sistem güncellemesi var, tekrar başlayın.",
            "Sıranız geldi ama listeden çıkarıldınız.",
            "Kahve molası var, daha sonra deneyin.",
            "Yetkili kişi şu an yok.",
            "Dosyanız görünmez klasöre taşındı."
        ]
        
        print(f"Sonuç: {random.choice(engeller)}")
        print(f"Yeni tahmini süre: {bekleme * 2} saniye (arttı)")
        
        bekleme = min(bekleme * 1.5, 30)  # Max 30 saniye bekle ki sonsuz olmasın ama uzun olsun
        
        if deneme > 15:
            print("\n⚠️ UYARI: Bu döngü sonsuza kadar devam edebilir.")
            print("Ctrl+C ile çıkabilirsiniz. Ama çıksanız da sıranız gelmeyecek.")
            break
    
    print("\nİşlem tamamlandı. (Tamamlanmadı aslında.)")
    print("Teşekkürler. Lütfen tekrar sıraya girin.")

if __name__ == "__main__":
    print("=== SONSUZ BEKLEME LİSTESİ SİSTEMİ v1.0 ===")
    print("Ciddi bir projedir. Şaka değildir. (Ama biraz.)")
    
    try:
        isim = input("\nİsminizi girin (sıraya girmek için): ").strip()
        if not isim:
            isim = "Anonim Vatandaş"
        sonsuz_bekleme(isim)
    except KeyboardInterrupt:
        print("\n\nÇıkış yapıldı. Sıranız hala gelmedi. Normal.")
    except Exception as e:
        print(f"Beklenmeyen bürokratik hata: {e}")

# Gizli not: Bu yorum satırı, herkesin eşit olduğu tek yerin kuyruk olduğunu hatırlatır. Ama kuyruk da sonsuzdur.
# Base64: U2VyaW5kZSBiZWtsZW1layBlc2l0bGlrIGljaW4gZ2VyZWtsaSBkZWdpbGRpci4=
