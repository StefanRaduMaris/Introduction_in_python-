

clienti_luni=int(input("Clientii de luni sunt : "))
clienti_marti=int(input("Clientii de marti sunt : "))
clienti_miercuri=int(input("Clientii de miercuri sunt : "))
clienti_joi=int(input("Clientii de joi sunt : "))
clienti_vineri=int(input("Clientii de vineri sunt : "))
clienti_sambata=int(input("Clientii de sambata sunt : "))
clienti_duminica=int(input("Clientii de duminica sunt : "))

print(f'''Clientii de luni sunt : {clienti_luni} \n
Clientii de marti sunt : {clienti_marti} \n
Clientii de miercuri sunt : {clienti_miercuri} \n
Clientii de joi sunt : {clienti_joi} \n
Clientii de vineri sunt : {clienti_vineri} \n
Clientii de sambata sunt : {clienti_sambata} \n
Clientii de duminica sunt : {clienti_duminica}''')


clienti_zile_lucratoare=clienti_luni+clienti_marti+clienti_miercuri+clienti_joi+clienti_vineri
print(f"Au fost {clienti_zile_lucratoare} clienti in timpul saptamanii")

clienti_weekend=clienti_sambata+clienti_duminica
print(f"Au fost {clienti_weekend} clienti in weekend")

clieti_saptamana=clienti_zile_lucratoare+clienti_weekend
print(f"Au fost {clieti_saptamana} clienti in total" )

if clienti_duminica > clienti_sambata :
    print(clienti_duminica > clienti_sambata)
#print("Au fost mai multi clienti duminica")
#elif clienti_sambata > clienti_duminica :
#print("Au fost mai multi clienti sambata")
else :
   # print("Numarul de oameni din aceste zile este egal")
    print(clienti_duminica > clienti_sambata)

if clienti_zile_lucratoare > clienti_weekend:
    print("Au fost mai multi clienti in timpul saptamanii")
elif clienti_weekend>clienti_zile_lucratoare:
    print("Au fost mai multi clienti in weekend")
else:
    print("Numarul de clienti din weekend este egal cu cel al clientilor din timpul saptamanii")

if clieti_saptamana>1000 or clienti_weekend>500:
    print(f'''Saptamana a fost de succes , numarul clientilor din timpul saptamanii a fost {clienti_zile_lucratoare} \n
          si numarul de clienti din weekend a fost {clienti_weekend}''')
