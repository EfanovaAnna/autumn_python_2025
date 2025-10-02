# todo:
#
#  Единицы массы пронумерованы следующим образом: 1 — килограмм, 2 — миллиграмм, 3 — грамм,
#  4 — тонна, 5 — центнер. Дан номер единицы массы и масса тела M в этих единицах (вещественное число).
#  Вывести массу данного тела в килограммах
def weight_in_kilograms(number, weight):
    if number == 1:
        return weight
    elif number == 2:
        return weight / 1000000
    elif number == 3:
        return weight / 1000
    elif number == 4:
        return weight * 1000
    else:
        return mass * 100

number = int(input("Введите номер от 1 до 5:"))
weight = float(input("Введите массу тела: "))

Total_in_kilograms = weight_in_kilograms (number, weight)
print("Масса тела в килограммах:" , Total_in_kilograms)



