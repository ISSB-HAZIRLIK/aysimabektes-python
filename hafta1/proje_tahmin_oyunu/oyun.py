import random
sayı=random.randint(1,100)
print(sayı)
tahmin=int(input("Tahminin:"))
if tahmin < sayı:
    print("Daha büyük bir sayı söyle")
elif tahmin >sayı:
    print("Daha küçük bir sayı söyle")
else:
    print("Tebrikler!!!")
