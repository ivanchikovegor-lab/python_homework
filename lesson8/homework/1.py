"""
Написать функцию  которая принимает фамилию имя и отчество одной стройкой, 
а возвращает в виде краткого формата. 
Функция должна содержать необязательный параметр в виде логического значения 
и в зависимости от него возвращала ФИО в двух следующих форматах:
 -  Николаев И.С. 
 -  И.С.Николаев


"""

def format_name(full_name: str, surname_first: bool = True) -> str:
   
    parts = full_name.split()
    if len(parts) != 3:
        raise ValueError("Ожидается ФИО из трёх слов")
    
    surname, name, patronymic = parts[0], parts[1], parts[2]
    initials = name[0] + "." + patronymic[0] + "."
    
    if surname_first:
        return f"{surname} {initials}"
    return f"{initials} {surname}"


try:
    print(format_name("Николаев Иван Сергеевич"))           
    print(format_name("Николаев Иван Сергеевич", False)) 
    print(format_name("Николаев Иван")) 
except ValueError as e:
    print(f"Ошибка: {e}")
  