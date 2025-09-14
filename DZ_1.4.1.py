"""
1.4.1 Напишите функцию get_middle(start, end), которая находит среднее арифметическое значение в отрезке от start до end
"""

def get_middle(start,end):
    srt_chisel=list(range(start,end+1))
    return sum(srt_chisel)/len(srt_chisel)

def input_number (label:str):
    str = input(f"{label}: ")
    while not str.isdigit():
        str = input(f"Ошибка! {label}: ")
    else:
        return int(str)

print ("1.4.1 Напишите функцию get_middle(start, end), которая находит среднее арифметическое значение в отрезке от start до end\n")
start = input_number("Введите начало отрезка (число >= 0)")
end = input_number("Введите конец отрезка (число >= 0)")
print (f"Среденее арифметическое отрезка чисел от {start} до {end} = {get_middle(start,end)}")

