'''
Написать функцию, которая вычисляет  факториал переданного в нее числа без рекурсии.

'''

def factorial(a: int) -> int:
    
    if not isinstance(a, int):
        raise TypeError("Аргумент должен быть целым числом")
    if a < 0:
        raise ValueError("Факториал определён только для неотрицательных чисел")
    
    result = 1
    for i in range(2, a + 1):
        result *= i
    return result


print(factorial(5))   
print(factorial(10))  