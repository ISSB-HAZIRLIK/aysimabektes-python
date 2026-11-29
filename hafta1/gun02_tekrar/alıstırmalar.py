#A şıkkı:Kullanıcı adı ve şehri al.
Kullanıcıadı="Aysima"
Şehir="Bursa" 
print(f"{Kullanıcıadı},{Şehir}'dan selamlar!")
#B şıkkı:Doğum tarihi hesaplama
dogumyılı=2006
print(f"{2027-2006} yaşında olacaksın")
#C şıkkı:Dikdörtgenin alanını ve çevresini hesaplama
kısakenar=float(input("Kısa kenarı girin:"))
uzunkenar=float(input("Uzun kenarı girin:"))
alan=kısakenar * uzunkenar
cevre=2*(kısakenar + uzunkenar)
print(f"Dikdörtgenin alanı: {alan},çevresi:{cevre}")
#D şıkkı:Girilen dakikayı saat ve dakikaya çevirme
toplamdakika=int(input("Dakika girin:"))
saat=toplamdakika // 60
kalandakika=toplamdakika %60
print(f"{saat} saat {kalandakika} dakika")