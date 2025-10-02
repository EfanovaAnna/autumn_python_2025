#todo: Даны три точки A , B , C на числовой оси. Найти длины отрезков AC и BC и их сумму.
# Примечание: все точки получаем через функцию input().
A = int(input('Введите значение точки А'))
B = int(input('Введите значение точки B'))
C = int(input('Введите значение точки C'))


length_AC = abs(C-A)
length_BC = abs(C-B)

sum_of_lengths = length_AC + length_BC
print('Длина АС' , length_AC)
print('Длина BС' , length_BC)
print("Сумма длин отрезков AC и BC =", sum_of_lengths)

