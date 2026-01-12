import random


print("---------------------------------------- 1 UZD ----------------------------------------")

name = "Aleks"
surname = "Kul"
gimimo_metai = 1989
sie_metai = 2026

print("As esu "+name+ " "+ "Man nera "+ str(sie_metai-gimimo_metai))

print("---------------------------------------- 2 UZD ----------------------------------------")

number_1 = random.randint(0,4)
number_2 = random.randint(0,4)
print(number_1)
print(number_2)
if number_1!=0 and number_2!=0:
    if number_1 > number_2:
        print(round((number_1 / number_2),2))
    elif number_2 > number_1:
        print(round((number_2 / number_1),2))
elif number_1==number_2:
    print("Neatitinka salygos")
else: print("Neatitinka salygos")

print("---------------------------------------- 3 UZD ----------------------------------------")

nr1 = random.randint(0,25)
nr2 = random.randint(0,25)
nr3 = random.randint(0,25)

print(nr1,nr2,nr3)

if (nr1<nr2<nr3) or (nr3<nr2<nr1):
    print(nr2)
elif (nr2<nr1<nr3) or (nr3<nr1<nr2):
    print(nr1)
elif (nr1<nr3<nr2) or (nr2<nr3<nr1):
    print(nr3)
else: print("Neatitinka salygos")

print("---------------------------------------- 4 UZD ----------------------------------------")

a = random.randint(0,10)
b = random.randint(0,10)
c = random.randint(0,10)

print(a,b,c)

if a==0 or b==0 or c==0 :
    print("Negalima sudaryti trikampi")
elif a + b > c or a + c > b or b + c > a:
    print("Galima sudaryti trikampi")
else: print("Negalima sudaryti trikampio")

print("---------------------------------------- 5 UZD ----------------------------------------")

a = random.randint(0,2)
b = random.randint(0,2)
c = random.randint(0,2)
d = random.randint(0,2)
print(a,b,c,d)
nuliu = 0
vienetu = 0
dvejietu = 0

if a==0:
    nuliu += 1
elif a==1:
    vienetu +=1
else: dvejietu +=1

if b==0:
    nuliu += 1
elif b==1:
    vienetu +=1
else: dvejietu +=1

if c==0:
    nuliu += 1
elif c==1:
    vienetu +=1
else: dvejietu +=1

if d==0:
    nuliu += 1
elif d==1:
    vienetu +=1
else: dvejietu +=1

print("Nuliu " + str(nuliu))
print("Vienetu " + str(vienetu))
print("Dvejietu " + str(dvejietu))


print("---------------------------------------- 6 UZD ----------------------------------------")

a = random.randint(-10,10)
b = random.randint(-10,10)
c = random.randint(-10,10)

print(a,b,c)

if a<=0:
    print("("+ str(a) +")")
elif a>0:
    print("["+ str(a) +"]")

if b<=0:
    print("("+ str(b) +")")
elif b>0:
    print("["+ str(b) +"]")

if c<=0:
    print("("+ str(c) +")")
elif c>0:
    print("["+ str(c) +"]")


print("---------------------------------------- 7 UZD ----------------------------------------")

zvakes_kaina = 1
kiekis = random.randint(5,3000)

print(kiekis)

if 1000<kiekis<2000:
    print("Perka " + str(kiekis) + " Viso moketi " + str((zvakes_kaina-zvakes_kaina*0.03)*kiekis)+" Eur")
elif kiekis>2000:
    print("Perka " + str(kiekis) + " Viso moketi " + str((zvakes_kaina-zvakes_kaina * 0.04)* kiekis )+" Eur")
else: print("Perka " + str(kiekis) + " Viso moketi " + str(zvakes_kaina*kiekis) +" Eur")

print("---------------------------------------- 8 UZD ----------------------------------------")

a = random.randint(0,100)
b = random.randint(0,100)
c = random.randint(0,100)
vid =(a+b+c)/3
print(a,b,c)

if 90>=vid>=10:
    print("Vidurkis " + str(round(vid,0)) + " tarp 10 ir 90")
elif vid<10:
    print("Vidurkis " + str(round(vid,0)) + " maziau negu 10")
else: print("Vidurkis " + str(round(vid,0)) + " daugiau negu 90")

print("---------------------------------------- 8.1 UZD ----------------------------------------")# kai visi netinka neveikia

# a = random.randint(0,100)
# b = random.randint(0,100)
# c = random.randint(0,100)
a=5
b=6
c=7
vid =(a+b+c)/3
print(a,b,c)


print("Vidurkis " + str(round(vid)))

if 90<=a or a<=10:
    if 90<=b or b<=10:
        print("Vidurkis atmetus netinkamas reiksmes1 "+ str(c))
    elif 90<=c or c<=10:
        print("Vidurkis atmetus netinkamas reiksmes2 "+ str(b))
    else: print("Vidurkis atmetus netinkamas reiksmes3 "+ str(round((b+c)/2)))

elif 90<=b or b<=10:
    if 90<=a or a<=10:
        print("Vidurkis atmetus netinkamas reiksmes4 " + str(c))
    elif 90<=c or c<=10:
        print("Vidurkis atmetus netinkamas reiksmes5 "+ str(a))
    else: print("Vidurkis atmetus netinkamas reiksmes6 "+ str(round((a+c)/2)))
elif 90<=c or c<=10:
    if 90<=a or a<=10:
        print("Vidurkis atmetus netinkamas reiksmes7 " + str(b))
    elif 90<=b or b<=10:
        print("Vidurkis atmetus netinkamas reiksmes8 "+ str(a))
    print("Vidurkis atmetus netinkamas reiksmes9 "+ str(round((a+b)/2)))
else: print("Nera ka atmest")

print("---------------------------------------- 8.2 UZD ----------------------------------------")
a = random.randint(0,100)
b = random.randint(0,100)
c = random.randint(0,100)
sum1=0
count=0
print(a,b,c)
if 90>=a>=10:
    sum1+=a
    count+=1
if 90>=b>=10:
    sum1 += b
    count += 1
if 90>=c>=10:
    sum1 += c
    count += 1
if count==0:
    print("nera tinkamu skaiciu")
print("Vidurkis atmetus netinkamas reiksmes " + str(round((sum1/count),0)))

print("---------------------------------------- 9 UZD ----------------------------------------")

valanda = random.randint(0,24)
minute = random.randint(0,60)
sekunde = random.randint(0,60)
pap_laikas = random.randint(0,300)
print(pap_laikas)
print(str(valanda) + " Val " + str(minute) + " min " + str(sekunde))

if pap_laikas==300:
    print("Ateitis " + str(valanda) + " Val " + str(minute+5) + " min " + str(sekunde))
elif 300>pap_laikas>=240:
        if (sekunde+(pap_laikas-240))>=60:
            print("Ateitis " + str(valanda) + " Val " + str(minute + 5) + " min " + str(sekunde+pap_laikas-240-60))
        else: print("Ateitis " + str(valanda) + " Val " + str(minute + 4) + " min " + str(sekunde+pap_laikas-240))
elif 240>pap_laikas>=180:
        if (sekunde+(pap_laikas-180))>=60:
            print("Ateitis " + str(valanda) + " Val " + str(minute + 4) + " min " + str(sekunde + pap_laikas - 180 - 60))
        else: print("Ateitis " + str(valanda) + " Val " + str(minute + 3) + " min " + str(sekunde+pap_laikas-180))
elif 180>pap_laikas>=120:
        if (sekunde+(pap_laikas-120))>=60:
            print("Ateitis " + str(valanda) + " Val " + str(minute + 3) + " min " + str(sekunde + pap_laikas - 120 - 60))
        else:    print("Ateitis " + str(valanda) + " Val " + str(minute + 2) + " min " + str(sekunde+pap_laikas-120))
elif 120>pap_laikas>=60:
        if (sekunde+(pap_laikas-60))>=60:
            print("Ateitis " + str(valanda) + " Val " + str(minute + 2) + " min " + str(sekunde + pap_laikas - 60 - 60))
        else:    print("Ateitis " + str(valanda) + " Val " + str(minute + 1) + " min " + str(sekunde+pap_laikas-60))
elif 60>pap_laikas>=1:
        if (sekunde+pap_laikas)>=60:
            print("Ateitis " + str(valanda) + " Val " + str(minute + 1) + " min " + str(sekunde + pap_laikas - 60))
        else:    print("Ateitis " + str(valanda) + " Val " + str(minute) + " min " + str(sekunde+pap_laikas))
else: print("Laikas nepasikeite")




# /
# // grazina sveikaja dali
# % grazina liekana
print("---------------------------------------- 10 UZD ----------------------------------------")

a = random.randint(1000,9999)
b = random.randint(1000,9999)
c = random.randint(1000,9999)
d = random.randint(1000,9999)

print(a,b,c,d)

if d>c>b>a:
    print(a,b,c,d)
elif c<d<b<a:
    print(a,b,d,c)
elif d<b<c<a:
    print(a,c,b,d)
elif b<d<c<a:
    print(a,c,d,b)
elif c<b<d<a:
    print(a,d,b,c)
elif b<c<d<a:
    print(a,d,c,b)
elif d<c<a<b:
    print(b,a,c,d)
elif c<d<a<b:
    print(b,a,d,c)
elif d<a<c<b:
    print(b,c,a,d)
elif a<d<c<b:
    print(b,c,d,a)
elif c<a<d<b:
    print(b,d,a,c)
elif a<c<d<b:
    print(b,d,c,a)
elif d<b<a<c:
    print(c,a,b,d)
elif b<d<a<c:
    print(c,a,d,b)
elif d<a<b<c:
    print(c,b,a,d)
elif a<d<b<c:
    print(c,b,d,a)
elif b<a<d<c:
    print(c,d,a,b)
elif a<b<d<c:
    print(c,d,b,a)
elif c<b<a<d:
    print(d,a,b,c)
elif b<c<a<d:
    print(d,a,c,b)
elif c<a<b<d:
    print(d,b,a,c)
elif a<c<b<d:
    print(d,b,c,a)
elif b<a<c<d:
    print(d,c,a,b)
elif a<b<c<d:
    print(d,c,b,a)
else: print("Kazkas ne to")

