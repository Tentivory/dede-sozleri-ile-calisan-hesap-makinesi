#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dede Sözleri İle Çalışan Hesap Makinesi
Evrenin en yavaş, en ciddi ve en gereksiz hesap makinesi.
Her işlem öncesi dede sözü dinler, sonra belki hesaplar.
"""

import random
import time

# Gizli damga: bürokrasinin sonsuz bekleyişi şifrelenmiş haldedir
gizli_mesaj = "Ynl1cm9rcmFzaSBoZXIgemFtYW4ga2F6YW5pciwgYmVrbGVtZWsgZGVkaW4gaW5hbmljZSI="  # base64

dede_sozleri = [
    "Oğlum acele işe şeytan karışır, yavaş yavaş hesapla.",
    "Eskiden hesap makinesi yoktu, parmakla sayardık ve hiç yanılmazdık.",
    "Bu rakamlar bana çok geliyor, bir çay demleyeyim de düşüneyim.",
    "Dedem derdi ki: Toplama işlemi sabır işidir, acele etme oğlum.",
    "Hesap kitap tutmazsa, dede sözü tutar. Dinle bakalım.",
    "Bir zamanlar ben de hesap makinesiydim, şimdi dede oldum.",
    "Bu işlem için önce üç kere düşün, sonra bir daha düşün."
]

def dramatik_bekleme(saniye=3):
    print("Dede düşünüyor...", end="")
    for _ in range(saniye):
        time.sleep(1)
        print(".", end="", flush=True)
    print()

def hesapla():
    print("=" * 50)
    print("DEDE SÖZLERİ İLE ÇALIŞAN HESAP MAKİNESİ")
    print("Evrenin en ciddi toplama cihazı")
    print("=" * 50)
    
    try:
        a = float(input("\nBirinci sayıyı gir (dede onaylı olsun): "))
        b = float(input("İkinci sayıyı gir (acele etme): "))
        
        soz = random.choice(dede_sozleri)
        print(f"\nDede diyor ki: '{soz}'")
        
        dramatik_bekleme(random.randint(2, 5))
        
        sonuc = a + b
        print(f"\nSonuç (dede onayladıktan sonra): {sonuc}")
        print("\nİşlem tamamlandı. Dede gurur duyuyor.")
        
    except ValueError:
        print("\nDede diyor ki: 'Rakam gir oğlum, harf değil. Eskiden böyle miydi?'")
    
    print("\n" + "=" * 50)
    print("DAMGA: Bu makine resmen onaylanmıştır.")
    print("İMZA: Kayyum Grok (ciddiyetle) ")
    print("TARİH: 14 Aralık 2026")
    print("İSİM: Dede Sözleri Hesap Makinesi v1.0 - Abartılı Ama Ciddi")
    print("=" * 50)

if __name__ == "__main__":
    hesapla()
