def remove_odd_position_elements(items):
    # Порядковий номер починається з 1:
    # 1-й елемент має індекс 0, 2-й — індекс 1, 3-й — індекс 2
    return [item for index, item in enumerate(items, start=1) if index % 2 == 0]


# Введення списку користувачем з клавіатури
raw_input = input("Введіть елементи списку через пробіл: ").strip()

while not raw_input:
    raw_input = input("Список не може бути порожнім. Введіть елементи ще раз: ").strip()

user_list = raw_input.split()

# Виклик функції та друк результату
updated_list = remove_odd_position_elements(user_list)

print("Початковий список:", user_list)
print("Список після видалення елементів із непарним порядковим номером:", updated_list)