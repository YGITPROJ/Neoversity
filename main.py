from datetime import datetime, date, timedelta
import random
import re

# # Ex 1
# # Створіть функцію get_days_from_today(date), яка розраховує кількість днів між заданою датою і поточною датою.
# # Вимоги до завдання:
# # Функція приймає один параметр: date — рядок, що представляє дату у форматі 'РРРР-ММ-ДД' (наприклад, '2020-10-09').
# # Функція повертає ціле число, яке вказує на кількість днів від заданої дати до поточної.
# # Якщо задана дата пізніша за поточну, результат має бути від'ємним.
# # У розрахунках необхідно враховувати лише дні, ігноруючи час (години, хвилини, секунди).
# # Для роботи з датами слід використовувати модуль datetime Python.

# try:
#     dateStr = input("Enter date in yyyy-mm-dd format -> ")
#     dateObj = datetime.strptime(dateStr, "%Y-%m-%d").date()
#     dateNowObj = datetime.now().date()
#     dateDeltaObj = dateNowObj - dateObj

#     print(f"Left {dateDeltaObj.days} days")

# except ValueError:
#     print("Error: please enter the date in format yyyy-mm-dd (for example 2025-10-04)")

# # Ex 2
# # Щоб виграти головний приз лотереї, необхідний збіг кількох номерів на лотерейному квитку з числами,
# # що випали випадковим чином і в певному діапазоні під час чергового тиражу.
# # Наприклад, необхідно вгадати шість чисел від 1 до 49 чи п'ять чисел від 1 до 36 тощо.
# # Вам необхідно написати функцію get_numbers_ticket(min, max, quantity),
# # яка допоможе генерувати набір унікальних випадкових чисел для таких лотерей.
# # Вона буде повертати випадковий набір чисел у межах заданих параметрів,
# # причому всі випадкові числа в наборі повинні бути унікальні.


# def get_numbers_ticket(min: int, max: int, quantity: int) -> list[int]:
#     if min < 1 or max > 1000 or quantity > (max - min + 1):
#         return []
#     result = random.sample(range(min, max + 1), quantity)
#     return sorted(result)


# print(f"lucky number -> {get_numbers_ticket(1, 49, 6)}")

# # Ex 3
# # Розробіть функцію normalize_phone(phoneNumber), що нормалізує телефонні номери до стандартного формату,
# # залишаючи тільки цифри та символ '+' на початку.
# # Функція приймає один аргумент - рядок з телефонним номером у будь-якому форматі
# # та перетворює його на стандартний формат, залишаючи тільки цифри та символ '+'.
# # Якщо номер не містить міжнародного коду, функція автоматично додає код '+38' (для України).
# # Це гарантує, що всі номери будуть придатними для відправлення SMS.


# def normalize_phone(phoneNumber):
#     if isinstance(phoneNumber, str):
#         phoneNumber = re.sub(r"[^\d+]", "", phoneNumber)
#         if phoneNumber.startswith("380"):
#             phoneNumber = "+" + phoneNumber
#         elif phoneNumber.startswith("0"):
#             phoneNumber = "+38" + phoneNumber
#         elif not phoneNumber.startswith("+"):
#             phoneNumber = "+" + phoneNumber
#         return phoneNumber
#     elif isinstance(phoneNumber, list) or isinstance(phoneNumber, tuple):
#         phoneNumber = [normalize_phone(p) for p in phoneNumber]
#         return phoneNumber
#     else:
#         return f"{type(phoneNumber)} is not supported. Only string, list or tuple"


# phoneNumber = ["+38(050)123-32-34", "     0503451234", "38050-111-22-22"]
# print(f"yours numbers -> {normalize_phone(phoneNumber)}")

# Ex 4
# У межах вашої організації, ви відповідаєте за організацію привітань колег з днем народження.
# Щоб оптимізувати цей процес, вам потрібно створити функцію get_upcoming_birthdays,
# яка допоможе вам визначати, кого з колег потрібно привітати.
# Функція повинна повернути список всіх у кого день народження вперед на 7 днів включаючи поточний день.
# У вашому розпорядженні є список users,
# кожен елемент якого містить інформацію про ім'я користувача та його день народження.
# Оскільки дні народження колег можуть припадати на вихідні, ваша функція також повинна
# враховувати це та переносити дату привітання на наступний робочий день, якщо необхідно.

from datetime import datetime, timedelta


def get_upcoming_birthdays(users):
    today = datetime.now().date()
    upcoming_birthdays = []

    for user in users:

        birth_date = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        birthday_this_year = birth_date.replace(year=today.year)
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)
        delta_days = (birthday_this_year - today).days
        if 0 <= delta_days <= 7:
            if birthday_this_year.weekday() == 5:  # субота
                birthday_this_year += timedelta(days=2)
            elif birthday_this_year.weekday() == 6:  # неділя
                birthday_this_year += timedelta(days=1)
            upcoming_birthdays.append(
                {
                    "name": user["name"],
                    "congratulation_date": birthday_this_year.strftime("%Y-%m-%d"),
                }
            )

    return upcoming_birthdays


users = [
    {"name": "John Doe", "birthday": "1985.10.10"},
    {"name": "Jane Smith", "birthday": "1990.10.11"},
    {"name": "Bob Johnson", "birthday": "1992.10.12"},
    {"name": "Max Micelsen", "birthday": "1992.10.09"},
]

upcoming = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:")
for person in upcoming:
    print(person)
