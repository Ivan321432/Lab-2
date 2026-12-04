def find_most_frequent_digits(digits_input):
    # Множина всіх можливих цифр
    all_digits = set("0123456789")

    # Перетворює множину на список для підрахунку частоти входження кожної цифри
    # (оскільки звичайна множина не зберігає кількість повторень елементів)
    digits_list = list(digits_input)

    if not digits_list:
        return set()

    counts = {d: digits_list.count(d) for d in all_digits}
    max_count = max(counts.values())

    # Якщо жодна цифра не зустрічається
    if max_count == 0:
        return set()

    # Формує список цифр, яких найбільше
    most_frequent_list = [d for d, count in counts.items() if count == max_count]

    # Під час виведення на екран перетворюємо результуючий список на множину
    return set(most_frequent_list)


def print_set(result_set):
    print("Цифри, яких найбільше у наборі:", set(result_set))


# Введення набору цифр з клавіатури з перевіркою
raw_digits = input("Введіть набір цифр: ").strip()

while not raw_digits or not all(ch.isdigit() for ch in raw_digits):
    raw_digits = input("Помилка! Введіть коректний набір лише з цифр (0-9): ").strip()

result = find_most_frequent_digits(raw_digits)
print_set(result)