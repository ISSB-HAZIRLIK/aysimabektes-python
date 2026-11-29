#Kullanıcıdan bilgi alma
urun=input("Ürün adı:")
birimfiyatı=float(input("Birim fiyatı:"))
adet=int(input("Adet:"))
#Hesaplamalar
aratoplam=birimfiyatı *adet
kdv=aratoplam * 0.20
toplam=aratoplam + kdv
#Fiş çıktısı
print("-" * 30)
print(f"Ürün :{urun}")
print(f"Adet:{adet}*{birimfiyatı} TL")
print(f"Ara toplam:{round(aratoplam,2)}TL")
print(f"KDV(%30):{round(kdv,2)} TL")
print(f"TOPLAM:{round(toplam,2)}TL")
print("-" * 30)