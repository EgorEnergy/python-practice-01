import argparse
import sys
from datetime import datetime

def log_error(exc, message):
    with open("errors.log", "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {type(exc).__name__}: {exc}\n")
        f.write(f"Message: {message}\n\n") # пояснение к операции ошибки , контекст

def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


def is_even(n):
    return n % 2 == 0


def is_square(n):
    if n < 0:
        return False
    r = int(n ** 0.5)
    return r * r == n

def run_cli(): # команд режим, когда польз передал аргументы в ком стр
    parser = argparse.ArgumentParser(description="Анализ числа Вар 3") # создаем парсер, description текст покажется при --htlp
    parser.add_argument("number", help="целое число") # позиционный аргумент
    parser.add_argument("--prime", action="store_true", help="простое ли") # флаг
    parser.add_argument("--even", action="store_true", help="чётное ли")
    parser.add_argument("--square", action="store_true", help="полный квадрат ли")

    try: # ошибки в самих аргументахнет числа, неизвестный флаг
        args = parser.parse_args()
    except SystemExit as e:
        if e.code != 0:
            log_error(ValueError("Bad args"), "Ошибка в аргументах командной строки")
        return

    try: # пользователь мог ввести "abc" или "1.5" вместо целого
        number = int(args.number)
    except ValueError as exc:
        log_error(exc, f"Не удалось преобразовать '{args.number}' в int")
        print(f"Ошибка '{args.number}' не целое число")
        return

    # Если ни один флаг не указан - показываем все три проверки
    do_all = not (args.prime or args.even or args.square)

    print(f"Число ввода: {number}")
    if args.prime or do_all:
        print(f"Prime: {'yes' if is_prime(number) else 'no'}")
    if args.even or do_all:
        print(f"Even: {'yes' if is_even(number) else 'no'}")
    if args.square or do_all:
        print(f"Square: {'yes' if is_square(number) else 'no'}")


class Variant3: # With GitHub use
    def run(self):
        while True:
            try:
                num = int(input("\nВведите целое число (0 для выхода): "))
            except ValueError:
                print("нужно ввести целое число!")
                continue

            if num == 0:
                break

            print(f"Ваше число: {num}")

            if num > 0:
                print("+: да")
            else:
                print("+: нет (отрицательное)")

            if num % 2 == 0:
                print("Четное: да")
            else:
                print("Четное: нет")

            if num % 3 == 0:
                print("Делится на 3: да")
            else:
                print("Делится на 3: нет")

            if num % 5 == 0:
                print("Делится на 5: да")
            else:
                print("Делится на 5: нет")

            n = abs(num) # Простое ли число
            if n < 2:
                print("Простое: нет")
            else:
                flag = True  # пока считаем простым
                # Проверяем делители от 2 до корня из n
                for d in range(2, int(n ** 0.5) + 1):
                    if n % d == 0:
                        flag = False
                        break
                if flag:
                    print("Простое: да")
                else:
                    print("Простое: нет")

            digitsData = len(str(abs(num))) # Количество цифр
            print(f"Количество цифр {digitsData}")

            # Проверка на полный квадрат
            #  Полный квадрат - это число, которое получается при умножении целого числа на само себя (например, 49 = 7*7)
            if num >= 0:  # Отрицательные числа не могут быть полными квадратами
                # Извлекаем корень (возводим в степень 0.5) и отбрасываем дробную часть через int()
                root = int(num ** 0.5)
                # Если корень умноженный сам на себя дает исходное число значит это полный квадрат
                if root * root == num:
                    print("Полный квадрат ++++")
                else:
                    print("Полный квадрат ----")
            else:
                print("Полный квадрат нет (число отрицательное)")

            again = (input("Проверить ещё одно число yes/no ")
                    .strip().lower())
            if again != "yes":
                print("vse)")
                break

class Main:
    def run(self):
        if len(sys.argv) > 1: # там есть что-то кроме имени файла
            run_cli()
            return
        while True:
            print("3 - Вариант 3. Проверка числа")
            print("0 - Выход")
            choiceMain = input("Выбери вариант: ").strip()

            if choiceMain == "0":
                print("Выход из программы.")
                break
            elif choiceMain == "3":
                Variant3().run()

            else:
                print("Нет такого варианта")
Main().run()