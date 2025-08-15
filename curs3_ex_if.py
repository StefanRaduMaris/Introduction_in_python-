

# # Alexa verifica numarul de clienti din ultimul raport
# clienti = int(input("Introduceti numarul de clienti pentru azi: "))

# if clienti > 0:
#     print("Vanzari active.")

# # Alexa analizeaza numarul de tranzactii in timpul zilei
# tranzactii = int(input("Introduceti numarul de tranzactii: "))

# # Verificam daca numarul de tranzactii este impar
# if not (tranzactii % 2 == 0) :
#     print(f"Numarul de tranzactii este impar.{tranzactii}")
# else:
#     print(f"Numarul de tranzactii este par.{tranzactii}")

# Alex cere utilizatorului sa introduca numarul de clienti si informatia privind reducerile
# numar_clienti = int(input("Introduceti numarul de clienti de azi: "))
# reducere = input("Au folosit clientii reducerea (da/nu)? ")

# # Verificarea conditiilor pentru recomandari catre echipa de vanzari
# if numar_clienti > 100 and reducere == "da":
#     print("Vanzare reusita, datorita reducerilor!")

# if numar_clienti > 100 and reducere == "nu":
#     print("Vanzare buna, dar puteti atrage mai multi clienti facand reduceri.")

# if 50 <= numar_clienti <= 100 and reducere == "da":
#     print("Vanzare solida, reducerile au dat roade. Ganditi-va la reduceri mai mari.")

# if 50 <= numar_clienti <= 100 and reducere == "nu":
#     print("Vanzare solida, dar se poate imbunatati prin introducerea reducerilor.")

# if numar_clienti < 50 and reducere == "da":
#     print("Vanzare slaba, desi sunt oferite reduceri. Luati in considerare promotii suplimentare.")

# if numar_clienti < 50 and reducere == "nu":
#     print("Vanzare slaba. Introduceti urgent masuri precum reduceri sau oferte speciale.")



# numar_clienti=int(input("Introduceti numarul de clienti : "))
# numar_clieti_mediu=100

# if numar_clienti > numar_clieti_mediu :
#     print("Numarul de clienti este peste medie")

# stocuri = 60
# if stocuri < 50:
#     print("Avertizare: Stocuri reduse.")
# else:
#     print("Stocuri stabile.")

# lapte=input("Avem lapte in frigider ? (da/nu) ")

# if lapte == 'da':
#     print('cafea cu lapte')
# else :
#     print('cafea neagra')

# # Introducerea numarului de unitati vandute si informatiile despre stocuri
# numar_vandute = int(input("Introducetii numarul de unitati vandute: "))
# stocuri = int(input("Introduceti numarul de unitati ramase in stoc: "))

# # Verificarea rezultatelor de vanzari
# if numar_vandute >200:
#     print("Vanzari foarte bune")
#     print("Recomand sa marim stocurile")

# if numar_vandute > 100:
#     print("Vanzare reusita.")
# else:
#     print("Vanzare sub asteptari. Propuneti actiuni promotionale.")

# # Verificarea starii stocurilor
# if stocuri < 50:
#     print("Avertizare: Stocuri reduse. Trebuie comandate produse noi.")
# else:
#     print("Stocuri la nivel satisfacator.")
    

# numar_clienti=int(input("Introduceti numarul de clienti  "))
# reducere=input("S-au folosit reduceri? (da/nu)")

# if numar_clienti >100 and reducere == 'da':
#     print("Vanzare reusita")
# else:
#     print("Ar trebui promotii")


# stocuri_ramase=int(input("Introduceti numarul de stocuri ramase : "))
# unitati_vandute=int(input("Unitati vandute :"))
# prag=100
# r1=0
# r2=0

# if stocuri_ramase < prag:
#     print("Refacere stocuri")
#     r1=r1+1
# if unitati_vandute <200:
#     print("Ar trebui activitati promotionale")
#     r2=r2+1

# if r1 % 2 != 0 and r2 % 2 != 0:
#     print("Activitati promo")
    

# meteo = "soare"
# temperatura = 20  # In grade Celsius
# vant='da'

# if meteo == "ploaie" and temperatura < 15:
#     print("Ia-ti umbrela!")
#     print("Imbraca o geaca, e frig!")
#     if vant =='da':
#         print("Trebuie geaca de vant !")
#     else:
#         print("Nu trebuie geaca de vant")
# elif meteo == "soare" and temperatura > 25 : 
#     print("Pune-ti ochelari de soare si imbraca-te mai lejer!")
# else:
#     print("Vremea e cam ciudata")
#     if vant =='da':
#         print("Trebuie geaca de vant !")
#     else:
#         print("Nu trebuie geaca de vant")

status_client=input("Introduceti statusul clientului (normal/membru) ")
suma_cheltuita=float(input("Introduceti suma cheltuita "))

if status_client == "membru":
    if suma_cheltuita < 100 :
        print("Reducere 5 %")
    elif 100 <= suma_cheltuita < 500 :
        print("Reducere 10 % ")
    elif 500 <= suma_cheltuita :
        print("Reducere 15 %")
else :
    if suma_cheltuita < 100 :
        print("Fara reducere")
    elif 100 <= suma_cheltuita < 500 :
        print("Reducere 5 % ")
    elif 500 <= suma_cheltuita :
        print("Reducere 10 %")
print("Va mai asteptam !")



