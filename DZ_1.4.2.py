"""
С клавиатуры вводятся N чисел. Составьте программу, которая определяет количество отрицательных,
количество положительных и количество нулей среди введенных чисел. Значение N вводится с клавиатуры.
При вводе нечислового значения вывести сообщение об ошибке и просим ввести повторно именно числовое
значение. Используйте цикл for.
"""
count_pos = count_neg = count_0 = 0

def input_int (label:str):
    while True:
        try:
            number = int(input(f"{label}"))
            break
        except ValueError:
            print(f"Ошибка! Повторите ввод числа.")
    return number

numb = input_int("Укажите сколько чисел будете вводить: ")  #Да, можно ввести отрицательное число, нужна еще проверка.

for i in range(0,numb):
    number = input_int(f"Введите число №{i+1}: ")
    if number > 0:
        count_pos += 1
    elif number < 0:
        count_neg += 1
    else:
        count_0 += 1
    i=+1
print (f"\nПоложительных: {count_pos}\nОтрицательных: {count_neg}\nРавных нулю: {count_0}")