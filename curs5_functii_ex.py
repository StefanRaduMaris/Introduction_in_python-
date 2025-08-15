


# def decizie_incaltaminte(meteo) :
#     if meteo == "ploaie":
#         intensitate_ploaie = input("Ploaie usoara sau puternica? (usoara/ puternica)")
#         if intensitate_ploaie == 'usoara':
#             print("Adidasi impermeabili")
#         elif intensitate_ploaie == 'puternica' :
#             return "Recomandam cizme din cauciuc."
#     elif meteo == "soare":
#         return "Purtati sandale usoare."
#     elif meteo == 'zapada:':
#         return "Incaltati-va cu cizme calduroase."
#     elif meteo == 'alte conditii':
#         return "Poarta papuci confortabili."
    
# vremea_curenta= "ploaie"
# recomandare = decizie_incaltaminte(vremea_curenta)
# print(f'{recomandare}')

# def ore_sarcini(ore_lucrate):
#     for numar in ore_lucrate:
#         total = 0
#         total = sum(ore_lucrate)
#     return f'Totalul de ore = {total}'

# lista_ore = [1.5 , 0.3, 0.7, 2 ,3.5]
# ore_muncite = ore_sarcini(lista_ore)
# print(f'{ore_muncite}')

# def total_timp (pret, discount):
#     pret_nou = pret - (pret*discount)/100
#     return pret_nou

# print(total_timp(600,50))

# def verificare_vip(cheltuieli_saptamanale):
#     total = 0
#     for cheltuiala in cheltuieli_saptamanale:
#         total += cheltuiala
#         print(f"total = {total}")
#     if total > 2500 :
#         return True
#     else :
#         return False

# cheltuieli_client_1 = [ 99, 1200 , 80, 0, 0, 0, 1300]
# cheltuieli_client_2 = [ 70, 90, 110, 5, 5, 5 ,0]
# cheltuieli_client_3 = [ 10, 10, 20, 10, 10, 20 ,10]

# print(f"Clientul 1 este client VIP : {verificare_vip(cheltuieli_client_1)}")
# print(f'Clientul 2 este client VIP : {verificare_vip(cheltuieli_client_2)}')
# print(f'Clientul 3 este client VIP : {verificare_vip(cheltuieli_client_3)} ')

def verificare_discount(lista):
    pret = lista[0]
    discount = lista [1]
    pret_nou = pret - (pret*discount)/100
    return pret_nou

def verificare_vip(suma):
    if suma > 10000 :
        return "VIP"
    else :
        return False
clienti = [[15000 , 10],[10000 , 15],[25000 , 25],[100000 , 50]]

for client in clienti:
    if verificare_vip(verificare_discount(client)) == 'VIP':
        print (f'''Felicitari ! Deoarece va incadrati in sectiunea {verificare_vip(verificare_discount(client))} \n
                aveti de platit suma {verificare_discount(client)}''')
    else :
        print(f"Bine te-am intalnit ai de plata suma {verificare_discount(client)}")