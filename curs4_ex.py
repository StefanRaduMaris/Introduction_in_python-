# # #Diametrul cercului

# pi= 3.14
# raza=float(input("Introdu raza cercului : "))

# print(f"Diametrul este {pi*(raza*raza)}")

# #Taxa 20%

# Taxa=1.2

# pret=float(input("Introduceti pretul produsului : "))

# print(f"Pretul total este {pret*Taxa}")

# #Ghiceste numarul

# numar_introdus=int(input("Introduceti un numar de la 1 la 10 : "))
# print("Numarul meu este ", numar_introdus)
# calculator = 5

# if numar_introdus == calculator:
#     print("Ai ghicit")
# else:
#     print("Nu ai ghicit")

# #Ghiceste cu random


# import random

# numar_introdus = int(input("Introduceti un numar de la 1 la 10 : "))
# print(f"Numarul meu este {numar_introdus}")
# calculator = random.randint(1,10)
# print(f"Numarul calculatorului este {calculator}")

# if numar_introdus == calculator:
#     print("Ai ghicit")
# else:
#     print("Nu ai ghicit")

#Ghiceste cu while

import random

while True:
    numar_introdus = int(input("Introduceti un numar de la 1 la 10 : "))
    print(f"Numarul meu este {numar_introdus}")
    calculator = random.randint(1,10)
    print(f"Numarul calculatorului este {calculator}")

    if numar_introdus > 0 and numar_introdus < 11 :
        continue
    elif numar_introdus == calculator:
        print("Ai ghicit")
    else:
        print("Nu ai ghicit")

