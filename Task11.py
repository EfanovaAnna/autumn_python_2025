#  todo: Дан номер месяца (1 — январь, 2 — февраль, ...). Вывести название соответствующего
#  времени года ("зима", "весна" и т.д.).
def month_of_year(month_of_year):
    if 3 <= month_of_year <= 6:
        print('Сейчас весна')
    elif 6 <= month_of_year <= 9 :
        print('Сейчас лето')
    elif 9 <= month_of_year <= 11:
         print('Сейчас осень')
    else:
         print('Сейчас Зима')
print(month_of_year(int(input('введите номер месяца '))))
