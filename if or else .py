x'''
yil = int(input("Yilni kiriting: "))

if (yil % 4 == 0 and yil % 100 != 0) or (yil % 400 == 0):
    print("Kabisa yili")
else:
    print("Kabisa yili emas")
'''

'''
2
jihozlar = int(input('jihozlarni sonini kiriting : '))
vaqt = int(input('vaqtni kiriting (soat) : '))
if jihozlar < 5 and vaqt <8 :
    print("tejamkor")
elif jihozlar < 5 and vaqt >=8:
    print("o'rtacha itemol")
elif jihozlar >= 5 and vaqt <8:
    print("kop istemol")
else:
    print("haddan tashaqari iste'mol")
'''
'''
 3
harorat = int(input("qahva qanday haroratda : "))
if harorat > 60:
     print("ogoh bo'ling! judda issiq!")
elif <=30 harorat <=60:
    print("ideal!")
else:
    print('sovib qolgan')
'''
'''
4
telefon = int(input('telefoningiz zaryatkasi qancha:'))
if telefon < 10 :
    print('zaryadlash zarur!')
elif 10< telefon<=50 :
    print("yana biroz ishlatish mumkin")
elif telefon == 50:
     print('zaryad yetarli!')
else:
     print('zaryad yaxshi darajada!')
'''

'''
5
raqam=input("telefon raqamingizni kiriting: ")
raqam1=raqam[0:6]
if raqam1 in "+99820+99890+99891":
    print("BeeLine")
elif raqam1 in "+99893+99894+99850":
    print("Ucell")
elif raqam1 in "+99887+99888+99897":    
    print("Mobiuz")
elif raqam1 in "+99877+99899":
    print("Uzmobile")
elif raqam.startswith("+99898"):
    print("Perfectum")
elif raqam.startswith("+99833"):
    print("Humans")
else:
    print("Noma'lum operator")
'''


'''
6
email = input("email kiriting: ")
if "@" in email:
    print("email to'g'ri")
else:
    print("email noto'g'ri")
'''

'''
7
ball = int(input("qancha ball oldingiz: "))
if ball < 56:
    print("qoniqarsiz")
elif 56 <= ball <= 70:
    print('qoniqarli')
elif 71<= ball <=85 :
    print('yaxshi')
else:
    print("A'lo")
'''

'''
8
yosh = int(input("yoshigizni kiriting: "))
if yosh < 7:
    print("bepul")
elif 7<= yosh<= 17:
    print("5000 so'm")
elif 19<= yosh<=59:
    print("10000 so'm")
else:
    print("7000 so'm")
'''

'''
9
matn = input('matn kiriting(oxirida boshliq bolsin):')
if satr.endswith(" "):
    print(true)
else:
    print(false)
'''

'''
10
plastik_karta = input("karta raqam kiriting:")
if plastik_karta.isdigit() and len(plastik_karta)==16:
    print(True)
else:
    print(False)
'''


'''
11
narx = int(input("narxni kiriting: "))
if narx < 50000:
    print("chegirma yoq")
elif 50000 <= narx <= 100000:
    print("5% chegirma")
elif 100000 <= narx <= 200000:
    print("10% chegirma")
else:
    print("15% chegirma")
'''

'''
12
km = int(input("km kiriting: "))
if km <= 5:
    narx = 7000
elif km <=15:
    narx = 7000+(km-5)*1000
else:
     narx = 7000 + (10 * 1000) + (km- 15) * 2000

print(f"Yo‘lkira: {narx} so‘m")
'''


'''
13
togri = int(input("To‘g‘ri javoblar sonini kiriting: "))
notogri = int(input("Noto‘g‘ri javoblar sonini kiriting: "))

jami = togri + notogri

if jami == 0:
    print("Baholanmadi")
else:
    ball = (togri * 2) - (notogri * 1)
    print(f"Umumiy ball: {ball}")
'''

'''
14
vaqt = int(input("vaqtni kiriting: "))
if 9 <= vaqt <= 18 :
    print('ish vaqti')
elif 18 <= vaqt <= 23 :
    print('dam olish vaqti')
else:
    print('uyqu vaqti')
'''

rezyumen = int(input("tajribangi qancha: "))
if <= 3:
    print('boshlovchi')

