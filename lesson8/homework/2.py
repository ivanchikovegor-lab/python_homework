'''
Написать функцию которая принимает 2 стороны прямоугольника 
и возвращает либо площадь либо периметр в зависимости от дополнительного параметра.

'''

'''
Написать функцию которая принимает 2 стороны прямоугольника 
и возвращает либо площадь либо периметр в зависимости от дополнительного параметра.

'''
def rectangle(a: float, b: float, mode: str = "area") -> float:
    
    if a <= 0 or b <= 0:
        raise ValueError("Стороны должны быть положительными")
    
    if mode == "area":
        return a * b
    elif mode == "perimeter":
        return 2 * (a + b)
    else:
        raise ValueError(f"Неизвестный параметр: {mode!r}")

try:
    print(rectangle(3, 4, "area"))            
    print(rectangle(3, 4, "perimeter")) 
    print(rectangle(3, -4, "area"))
except ValueError as e:
    print(f"Ошибка: {e}")    
