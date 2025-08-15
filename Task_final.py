

def verificare_nume():    
    
    numele = input("Introduceti numele si prenumele : ")
    lista_nume = numele.split(" ")
    for i in lista_nume:
        if  len(lista_nume) > 1 and lista_nume[1] != '' :
            for i in lista_nume:
                nume = lista_nume[0]
                prenume = lista_nume[1]   
        
    else :
        print("Numele este incorect , incercati iar")
    
    print(f"Hello {nume}") 
    print(f"Bye {prenume}")

verificare_nume()
