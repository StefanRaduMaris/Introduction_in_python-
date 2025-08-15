

# contor = 0
# suma = 0 
# a = []
# b = []
# for contor in range (1,7):
#     print("Ccontor = ", contor)
#     x = input('Introduceti numere ')    
#     if x.isnumeric():
#         x=int(x)
#         suma = suma + x
#         if contor < 4:
#             print(x)
#             a.append(contor)
#         elif contor >3:
#             b.append(contor)  
#     else:
#         print("Other value ")
#     print(a,b)
#     print('Suma este ',suma)

# a = [1,2,3]
# b=[4,5,6]
# c = []
# suma = 0
# lungime_lista = 0
# if len(a) == len(b):
#         for i in range (len(a)):
#             c.append(a[i] + b[i])
                        
                
            
# print(c)


# lista_limba = ['Romana','Engleza','Spaniola','Franceza','Italiana']
# lista_raspuns = ['Buna ziua','Hello','Hola','Salut','Ciao']

# limba = input("Select a language :")

# index = lista_limba.index(limba)
# print(lista_raspuns[index])


lista = ['t','a','v','a','e','m','n','a']
freq = {}
for i in lista:
    freq[i] = freq.get(i, 0)+1
print(freq)
freq_max = 0
for key in freq:
    print(freq[key])
    if freq_max < freq[key]:
        freq_max = freq[key]

print(f'Valoarea maxima = {freq_max}')


    


