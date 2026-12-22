'''
запросить у пользователя логин пароль и возраст
вывести доступ разрешен:
    логин:admin   пароль:123456    возраст: любой    
    логин:vasya   пароль: vas123   возраст: менее 60
    логин:guest   пароль: любой    возраст:более 18
    
в остальных случаях - "доступ запрещен".

'''

login = input("Введите логин: ")
password = input("Введите пароль: ")
age = int(input("Введите возраст: "))

access = False

if login == "admin" and password == "123456":
    access = True
elif login == "vasya" and password == "vas123" and age < 60:
    access = True
elif login == "guest" and age > 18:
    access = True

if access:
    print("Доступ разрешён")
else:
    print("Доступ запрещён")