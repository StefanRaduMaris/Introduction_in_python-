

clienti_luni=int(input("Clientii de luni sunt : ")) #introducem numarul de clienti pentru fiecare zi 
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
 #afisam numerele introduse (numarul de clienti) pentru a verifica daca datele noastre au fost introduse corect

clienti_zile_lucratoare = clienti_luni + clienti_marti + clienti_miercuri + clienti_joi + clienti_vineri #calculam clientii din timpul saptamanii
print(f"Au fost {clienti_zile_lucratoare} clienti in timpul saptamanii")

clienti_zile_weekend = clienti_sambata + clienti_duminica #calculam clientii din weekend
print(f"Au fost {clienti_zile_weekend} clienti in weekend")

clienti_saptamana = clienti_zile_lucratoare + clienti_zile_weekend #calculam numarul total de clienti din toata saptamana
print(f"Au fost {clienti_saptamana} clienti in total" )

print("Duminică a fost o zi de vânzări mai bună decât sâmbătă") if clienti_duminica > clienti_sambata \
else print("Sâmbătă a fost o zi de vânzări mai bună decât duminică") #if ternar comparare cele 2 zile de weekend

if clienti_zile_lucratoare > clienti_zile_weekend:
    print("Au fost mai multi clienti in timpul saptamanii")
else :
    print("Au fost mai multi clienti in weekend")  #structura if-else pt comparare nr clienti din timpul saptamanii cu nr clienti weekend

if clienti_sambata >= 100 and clienti_duminica >=100 :
    print('Ambele zile de weekend au avut mai mult de 100 de clienți')
elif clienti_sambata >= 100  or clienti_duminica >= 100 :
    print('Doar o zi de weekend a avut mai mult de 100 de clienț')
else:
    print('Nici o zi de weekend nu a avut mai mult de 100 de clienț')
#structura elif pentru comparare numar de clienti in weekend


