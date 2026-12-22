"""
Запросить фразу 
    - вывести на экран количество уникальных символов
    - вывести на экран количество уникальных слов
    -* вывести символ который встречался чаще всего

"""

text = input("Введите фразу: ")


chars = set(text)
print("Количество Уникальных символов:", len(chars))

words = text.split()
unique_words = set(words)
print("Количество уникальных слов:", len(unique_words))

most_common_char = max(chars, key=text.count)
print("Самый частый символ:", most_common_char)
