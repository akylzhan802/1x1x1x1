while True:
    print("\n--- Калькулятор ---")
    print("Доступные операции: +, -, *, /")
    print("Введите 'выход' для завершения работы")

    operation = input("Выберите операцию: ").strip()

    if operation.lower() == "выход":
        print("Работа завершена.")
        break

    if operation not in ("+", "-", "*", "/"):
        print("Ошибка: неизвестная операция. Попробуйте снова.")
        continue

    try:
        num1 = float(input("Введите первое число: "))
        num2 = float(input("Введите второе число: "))
    except ValueError:
        print("Ошибка: нужно вводить именно числа.")
        continue

    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        if num2 == 0:
            print("Ошибка: деление на ноль невозможно.")
            continue
        result = num1 / num2

    print(f"Результат: {num1} {operation} {num2} = {result}")
