'''
Запросить 3 числа. Вывести наибольшее  из них. Решить используя if.
'''

numbers = list(map(int, map(input, ["Введите число: "] * 3)))

if numbers[0] >= numbers[1] and numbers[0] >= numbers[2]:
    print("Наибольшее число:", numbers[0])
elif numbers[1] >= numbers[0] and numbers[1] >= numbers[2]:
    print("Наибольшее число:", numbers[1])
else:
    print("Наибольшее число:", numbers[2])