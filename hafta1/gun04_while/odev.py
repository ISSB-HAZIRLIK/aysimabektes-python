bakiye = 1000
while True:
 print("ATM ANASAYFASI")
 print("1-Bakiyeniz")
 print("2-Para yatırın")
 print("3-Para çek")
 print("4-Çıkış")
 secim = input("Seçiminiz(1-4):")
 if secim == "1":
  print(f"Güncel bkiyeniz:{bakiye}TL")
 elif secim =="2":
  miktar = float(input("Yatırmak istediğiniz miktar:"))
  if miktar > 0:
   bakiye += miktar
   print(f"Yeni bakiyeniz:{bakiye}TL")
  else:
   print("Geçersiz miktar girdiniz.")
 elif secim == "3":
  miktar= float(input("Çekmek istediğiniz miktarı giriniz:"))
  if miktar > bakiye:
   print("Yetersiz bakiye.")
  elif miktar <= 0:
   print("Geçersiz miktar girdiniz!")
  else:
   bakiye -= miktar
   print(f"Yeni bakiyeniz:{bakiye}TL")
 elif secim == "4":
  print("İyi günler dileriz:")
  break
 else:
  print("Geçersiz seçim,lütfen 1 ile 4 arasında sayı giriniz.")
  