import random
tahmin=0
sayı=random.randint(1,100)
while tahmin != sayı:
 tahmin=int(input("Tahminin:"))
 if tahmin < sayı:
    print("Daha büyük bir sayı söyle")
 elif tahmin >sayı:
    print("Daha küçük bir sayı söyle")
 else:
    print("Tebrikler!!!")
