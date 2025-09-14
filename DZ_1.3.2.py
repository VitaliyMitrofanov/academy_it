"""
Вывести все простые числа от 2 до 100
"""
"""
Пока "переоткрывал" формулу для определения простого числа наткнулся на очень элегантное решение с циклом for и range:
for chislo in range(2, 101):
    if all(chislo % i != 0 for i in range(2, int(chislo**0.5) + 1)):
        print(chislo, end=" ")
"""
print ("Вывести все простые числа от 2 до 100")
chislo = 2
while chislo <= 100:
    count_del = 1   # Сбрасываем счетчик кол-ва делителей
    delitel = 2     # Устанавливаем начальный делитель
    while delitel <= chislo and count_del <=2:
        if chislo % delitel ==0:
            count_del = count_del + 1
        delitel += 1
    if count_del <=2:
        print(f"{chislo} ", end="")
    chislo = chislo + 1

