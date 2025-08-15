

def verificare_nume():    
    while True:
        numele = input("Introduceti numele si prenumele : ")
        lista_nume = numele.split(" ")
        for i in lista_nume:
            if  len(lista_nume) > 1  :
                if  lista_nume[1] != '' :
                    for i in lista_nume:
                        nume = lista_nume[0]
                        prenume = lista_nume[1]
                else:
                    print("Numele este incorect , incercati iar")
            else :
    
                print("Numele este incorect , incercati iar")

verificare_nume()
