import random
tahmin=0
sayac = 0
sayı=random.randint(1,100)
while tahmin != sayı:
 tahmin=int(input("Tahminin:"))
 if tahmin < sayı:
    sayac += 1
    print("Daha büyük bir sayı söyle")
 elif tahmin >sayı:
    sayac += 1
    print("Daha küçük bir sayı söyle")
 else:
    print(f"Tebrikler!!! {sayac} denemde bildiniz.")
