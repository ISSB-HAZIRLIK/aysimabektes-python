import random
iyi =0
while True:
   print("1-Kolay (1,50)")
   print("2-Orta (1,100)")
   print("3-Zor(1,1000)")
   soru=input("Zorluk dercesini seçin:")
   if soru == "1":
      buyuksayı=50
      hak =10
   elif soru == "2":
      buyuksayı=100
      hak = 7
   elif soru == "3":
      buyuksayı=1000
      hak = 10
   else:
      print("Lütfen 1, 2 ya da 3 koşullarından birini giriniz!")
   sayı=random.randint(1,buyuksayı)
   deneme = 0
   while deneme < hak:
      tahminmetni=input("Tahmininizi giriniz:")
      if not tahminmetni.isdigit():
         print("Lütfen sayı giriniz:")
         continue
      tahmin = int(tahminmetni)
      deneme += 1
      if tahmin < sayı:
         print("Daha büyük bir sayı giriniz.")
      elif tahmin > sayı:
         print("Daha küçük bir sayı girin.")
      else:
         print(f"Tebrikler,{deneme} denemede bildiniz!")
         if iyi == 0 or deneme < iyi:
            iyi = deneme
         break
   else:
      print(f"Kaybettin , sayı {sayı}'ti")
   if iyi > 0:
         print(f"En iyi skor:{iyi} deneme")
         tekrar =input("Tekrar oynamak istermisiniz?(e/h)")
   if tekrar !="e":
            print("Görüşmek üzere.")
            
            