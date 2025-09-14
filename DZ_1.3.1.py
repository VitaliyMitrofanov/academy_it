"""
1.3.1 Напечатать таблицу умножения от 2 до 5.
"""

print("1.3.1 Напечатать таблицу умножения от 2 до 5.")
num_str = 2
while num_str <= 5:
    num_field = 2 #счетчик столбцов, он для каждой строки начинается с 1
    while num_field <= 5:
        print(f"{num_field}*{num_str}={num_field * num_str}\t",end='')
        num_field += 1
    print()
    num_str += 1