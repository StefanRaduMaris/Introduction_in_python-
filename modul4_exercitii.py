


# raspuns = 'nu'
# counter =0

# while raspuns == 'nu':
#     print('suna prieten')
#     counter+=1
#     print(f"numarul de apeluri este : {counter}")
#     if counter == 10:
#         raspuns = 'da'

# print("Am primit informatiile necesare")



# numar_dorit=int(input("Introduceti numarul maxim "))
# numar_curent=int(input("Introduceti numarul curent "))

# while numar_curent != numar_dorit :
#     if numar_curent > numar_dorit :
#         numar_curent -=1
#         print(f'Numar curent : {numar_curent}')
#     else :
#         numar_curent +=1
#         print(f'Numar curent {numar_curent}')

# print('Ziua cea mare a sosit')

# numar_maxim_cupoane = 100
# numar_maxim_zile = 45
# contor_cupoane = 0
# contor_zile = 0

# while contor_cupoane != numar_maxim_cupoane and contor_zile != numar_maxim_zile:
#     contor_cupoane_zi = int(input("Introduceti cupoanele din ziua aceasta "))
#     contor_cupoane = contor_cupoane + contor_cupoane_zi
#     contor_zile +=1
#     if numar_maxim_cupoane - contor_cupoane == 0 or numar_maxim_zile - contor_zile == 0 :
#         print("Campania s-a incheiat")
#     else :
#         print(f"Mai sunt {numar_maxim_cupoane - contor_cupoane} cupoane in joc \
#           si {numar_maxim_zile - contor_zile} zile de promotie")


# numar_articole = 50
# timp_livrare = 24 
# contor_articole = 0
# Livrare = False

# while numar_articole > 10 and timp_livrare >=8 :
#     contor_articole_vandute = int(input("Introduceti numarul de articole vandute : "))
#     numar_articole = numar_articole - contor_articole_vandute
#     print(f"Numarul de articole din stoc e {numar_articole}") 
#     timp_livrare -=8
#     print(f'Timp livrare {timp_livrare}')
#     print("Reanoire stoc") if numar_articole == 10  else  print("")
#     print("Timp suficien") if timp_livrare == 10 else print("Urgenta trebuie livrate produsele ")  
#     index_l = input("S-a facut livrarea ? da/nu ")
#     if index_l =='da':
#         Livrare = True
#         if Livrare == True:
#             timp_livrare = 24
            

# clienti = ['Sara', 'Tom', 'Lena', 'Max']
# numar_clienti = 4
# contor_clienti = 0
# while contor_clienti < numar_clienti :
#     print(f"Stimate {clienti[contor_clienti]}, ne face plăcere să vă oferim o reducere specială la toate produsele săptămâna aceasta!")
#     contor_clienti +=1

# clienti = ['Sara', 'Tom', 'Lena', 'Max']

# for persoana in clienti :
#     print(f"Stimate {persoana}, ne face plăcere să vă oferim o reducere specială la toate produsele săptămâna aceasta!")  

# clienti = ['Sara', 'Tom', 'Lena', 'Max']

# numar_emailuri=4
# for persoana in clienti:
#     for numar in range (1,numar_emailuri+1) :
#         if numar % 2 == 0 :
#             print(f'Stimate {persoana}, ne face plăcere să vă oferim o reducere specială la toate produsele săptămâna aceasta!')

# preturi = [120.50, 89.99, 45.00, 150.75, 60.00] 
# total=0
# print(f"Lista are {len(preturi)}")

# for i in range (1) :
#     for suma in preturi:
#         total = total + suma
#         print(f"Total = {total}")

# clienti = ["Marco", "Ana", "Lena", "Tom", "Iva"]
# clienti_loiali = ["Ana", "Tom", "Iva"]

# for client in clienti:
#     if not client in clienti_loiali:
#         print(f"Stimate {client}, avem o oferta speciala pentru dvs. pentru a deveni membru loial!")

# preferinte = ['sport', 'moda', 'tehnologie', 'electrocasnice', 'moda']

# for alegere in preferinte:
#     if alegere == 'sport':
#         print(f' "Oferta speciala pentru echipamentul sportiv!"')
#     elif alegere == 'moda' :
#         print(f'Cele mai noi colectii la pret redus!')
#     elif alegere == 'electrocasnice':
#         print(f"Reduceri la electrocasnice care va vor usura viata!")
#     else:
#         print(f"Vezi reducerile noastre")


# clienti = ['Sara', 'Tom', 'Lena', 'Marco', 'Ana']
# club_loial = ['Tom', 'Lena', 'Ana']
# club_premium = ['Ana']
# numar_achizitii = 10 


# for client in clienti:
#     if client in club_premium and numar_achizitii < 5:
#         print(f"Stimate {client}, aveti acces exclusiv la oferta noastra premium!")
#     elif client in club_loial or numar_achizitii != 0:
#         print(f"Draga {client}, va multumim pentru loialitate! Va asteapta o oferta speciala")
#     else:
#         print(f'Stimate {client}, alaturati-va clubului nostru si bucurati-va de beneficii!')

evaluari_comentarii = [4, 2, 3, 5, 1, 3, 4, 5, 2,5 ,5 ,5]
numar=0
for nota in evaluari_comentarii :
    if nota < 3:
        print(f'Irelevant')
        continue
    if nota == 5:
        print(f"Echipa a primit nota {nota}/5")
        break
    if nota == 4:
        print(f"Nota = {nota}")
    numar = numar + 1 
    print(f"Numar = {numar}")