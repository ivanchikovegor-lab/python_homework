'''
Написать функцию count_char, которая принимает строковое значение,
из которого создает и возвращает словарь, следующего вида:
{'буква': 'количество-вхождений-в-строку'}
Нельзя пользоваться collections.Counter!

'''

def count_char(text: str) -> dict:

    result = {}
    for char in text:
        if char == " ":
            continue
        result[char] = result.get(char, 0) + 1
    return result

print(count_char("Good morining!"))