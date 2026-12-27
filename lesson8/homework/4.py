'''

Написать функцию, которая возвращает любое число в виде денежной величины 
с разделителями групп разрядов в качестве пробела и валютой в конце. 
Денежная величина всегда должна содержать количество копеек в виде дух 
знаков после точки, даже если исходное число целое. 
*Нельзя использовать форматную строку.
Например: 1234567 -> "1 234 567.00 руб."

с помощью try перехватить возможные ошибки.
'''

def money(value) -> str:
    number = float(value)
    
    if number != number:
        raise ValueError("Число не может быть NaN")
    if number in (float("inf"), float("-inf")):
        raise ValueError("Число не может быть бесконечностью")
    if number < 0:
        raise ValueError("Число не может быть отрицательным")
    
    rubles_test = int(number)
    rubles = f"{rubles_test:_}".replace("_", " ")
    kopecks_test = str(int(number * 100) % 100)
    kopecks = kopecks_test if len(kopecks_test) == 2 else "0" + kopecks_test

    
    return rubles + "." + kopecks + " руб."

try:
    print(money(1234567))
    print(money("1234567.1"))
    print(money(-2))
except ValueError as e:
    print(f"Некорректное значение: {e}")
except TypeError as e:
    print(f"Неверный тип: {e}")

