#Gün: random 
import random
#randint:1'den 6 ya kadar arası rastgele sayı
zar = random.randint(1,6)
print("Zar:",zar)
#choice:Listeden gelişi güzel seçme
renk=["kırmızı","mavi","yeşil"]
print("Seçilen renk:",random.choice(renk))
#uniform:0 ile 1 arsında ondalıklı sayı
print("Ondalık:",random.random())
#shuffle:listeyi yerinde karıştırma
kart=[1,2,3,4,5,6,7,8,9]
random.shuffle(kart)
print("Karışık:",kart)
#semple:tekrar etmez a tane karakter seçer
print("Tahmin:",random.sample(range(1,50),6))