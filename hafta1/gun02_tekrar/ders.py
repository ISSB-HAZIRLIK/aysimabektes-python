#Tırnak içinde yazılan metinler "str" dir.
ad= "Aysima"        
#Python'da tam sayılara "int" kabul edilir.
yas=20            
#Ondalıklı sayılarıda "float" olarak kabul edilir.
boy=1.60           
#Değerin ya da kelimenin doğruluğunu belirtmek için "bool" kullanılır.
ogrenci=True      
#Depğerin türünü belirtmek için "type()" kullanılır
print(type(boy))  
#input kullanıcıya metin olarak verilir sayı gerekiyorsa "int()" ya ad "float()" kullanırız.
ad=input("Adınız?")
yas=int(input("Yaşın:"))
boy=float(input("Boyun:"))
print(type(True))
#İŞLEMLER:
# "/" Normal bölme işlemi.
13 / 2
#"//" tam bölme işlemi.
64 // 7
#"%" Kalanlı bölme işlemi.
9 % 2
#"**" üs alma.
5**6
#"*" tekrarlar.
6 * 20
Ad="Aysima"
yas=20
print(f"Merhaba {Ad},{yas} yaşındasın.")
print(f"Gelecek yıl {yas+1} yaşında olacaksın.")