
#pasareasca

# x = input("Introduceti cuvinte : ")
# print(x)
# x.lower()

# for ch in x:
#     if ch == 'a':
#          x= x.replace('a','apa')
#     elif ch == 'e':
#         x = x.replace('e','epe')
#     elif ch == 'i':
#         x = x.replace('i','ipi')
#     elif ch == 'o':
#          x = x.replace('o','opo')
#     elif ch == 'u':
#          x = x.replace('u','upu')

# print(x)

employee = { 
"name": "Robert", 
"age": 30, 
"salary": 8000, 
"city": "Bucharest" 
}

# employee['locatie'] = 'Bucharest'
# print(employee)

# if 'city' in employee:
#     del employee["city"]
   
# print(employee)

employee = { 
"name": "Robert", 
"age": 30, 
"salary": 8000, 
"city": "Bucharest" 
}

new_keys = ['name','age']

filtrat ={x : employee[x] for x in employee if x in new_keys}
print(filtrat)

