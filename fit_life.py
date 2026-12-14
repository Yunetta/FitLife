# 1. Знакомство и назначение констант
WATER_PER_KG = 30
WATER_COEFFICIENT = 1000
user_name = input("Как тебя зовут? ")
print("Привет,", user_name, "и добро пожаловать в общество здоровых людей.")
age = int(input("Укажи, пожалуйста, свой возраст: "))

# 2. Сбор данных
while True:
    weight_input = input("Укажи, пожалуйста, свой вес в кг (например, 58): ")
    try:
        weight = float(weight_input)
        break
    except ValueError:
        print("Ошибка: введи корректное целое число.")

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
        print("Ошибка: пожалуйста, введи корректное число (например, 1.58).")

# 3. Логика расчетов
bmi = weight / (user_height ** 2)
bmi_rounded = round(bmi, 1)

# Подсчет воды:
water_ml = weight * WATER_PER_KG
water_l = water_ml / WATER_COEFFICIENT
water_norm = round(water_l, 1)

# 4. Вывод
print(
    f"Имя: {user_name}, Возраст: {age}, "
    f"ИМТ: {bmi_rounded}, "
    f"Рекомендованная норма воды в сутки: {water_norm} литров",

)
print("Расчет окончен. Будьте здоровы!")
