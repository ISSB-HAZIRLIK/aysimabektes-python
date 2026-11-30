#Girilen puana göre harf notu hesaplar ve geçersiz puan uyarısı verir
puan=float(input("Puanını yaz:"))
if puan < 0 or puan > 100:
 print("Geçersiz puan")
elif puan >= 85:
  print("AA")
elif puan >= 70:
 print("BB")
elif puan >=50:
 print("CC")
else:
 print("FF")