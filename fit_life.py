# Проект FitLife - MVP версия 1.0

# 1. Знакомство
user_name = input("Как тебя зовут? ")
print("Привет,", user_name, "и добро пожаловать в общество здоровых людей.")
age = int(input("Укажи, пожалуйста, свой возраст: "))
<<<<<<< HEAD

# 2. Сбор данных
while True:
    weight_input = input(
        "Укажи, пожалуйста, свой вес в килограммах "
        "(например, 58): "
    )
=======


# 2. Сбор данных
while True:
    height = input("Укажи, пожалуйста, свой рост в метрах (например, 1.58): ")
    if "," in height:
        height = height.replace(",", ".")
        print(f"Обрати внимание для десятичных нужно использовать точку (.), " 
              f"а не запятую (,).")
    try:
        user_height = float(height)
        break
    except ValueError:
        print("Ошибка: пожалуйста, введи корректное число (например, 1.75).")

while True:
    weight_input = input(f"Укажи, пожалуйста, свой вес в килограммах" 
                         f"(например, 58): ")
>>>>>>> 912465488039351593af97737a991c3892368b1b
    try:
        weight = float(weight_input)
        break
    except ValueError:
        print("Ошибка: введи корректное целое число.")
<<<<<<< HEAD
=======

>>>>>>> 912465488039351593af97737a991c3892368b1b

while True:
    height = input("Укажи, пожалуйста, свой рост в метрах (например, 1.58): ")
    if "," in height:
        height = height.replace(",", ".")
        print("Обрати внимание для десятичных", end=" ")
        print("нужно использовать точку (.), а не запятую (,).")
    try:
        user_height = float(height)
        break
    except ValueError:
        print("Ошибка: пожалуйста, введи корректное число (например, 1.75).")

<<<<<<< HEAD
# 3. Расчет
bmi = weight / (user_height ** 2)
bmi_rounded = round(bmi, 1)
=======
# 3. Логика расчетов (Функции как "черный ящик": используем арифметику)
bmi = weight / (user_height ** 2)
bmi_rounded = round(bmi, 1)

>>>>>>> 912465488039351593af97737a991c3892368b1b

# Подсчет воды: вес * 30 мл
water_ml = weight * 30
water_l = water_ml / 1000
water_norm = round(water_l, 1)
<<<<<<< HEAD

# 4. Вывод красивого результата
print(f"Имя: {user_name}, Возраст: {age}, ИМТ: {bmi_rounded},"
=======


# 4. Вывод красивого результата
print(f"Имя: {user_name}, Возраст: {age}, ИМТ: {bmi_rounded}, " 
>>>>>>> 912465488039351593af97737a991c3892368b1b
      f"Рекомендованная норма воды в сутки: {water_norm} литров")
print("Расчет окончен. Будьте здоровы!")
