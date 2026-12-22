"""
дан словарь
d = {'one':11, 'two':22, 'hello':'python', True:False}
запросить номер элемента и удалить его из словаря с помощью del.

"""

d = {'one':11, 'two':22, 'hello':'python', True:False}
print(d)

number = int(input("Введите номер элемента для удаления: "))

key = list(d.keys())[number - 1]
del d[key]
print("Словарь после удаления элемента:", d, sep="\n")