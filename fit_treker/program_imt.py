print("Добро пожаловать на территорию здоровья")

user = input("Как вас зовут? ")
print(f"Привет, {user}! И ещё раз добро пожаловать в общество здоровых людей.")

age = int(input("Укажи, пожалуйста, свой возраст: "))

while True:
    height = input("Укажи, пожалуйста, свой рост в метрах (например, 1.58): ")
    if "," in height:
        height = height.replace(",", ".")
        print("Обратите внимание: для десятичных чисел нужно использовать точку (.), а не запятую (,).")
    try:
        user_height = float(height)
        break
    except ValueError:
        print("Ошибка: пожалуйста, введите корректное число (например, 1.75).")

while True:
    weight_input = input("Укажи, пожалуйста, свой вес в килограммах (например, 58): ")
    try:
        weight = int(weight_input)
        break
    except ValueError:
        print("Ошибка: введите корректное целое число.")

# Расчёт ИМТ
bmi = weight / (user_height ** 2)
bmi_rounded = round(bmi, 1)

# Расчёт нормы воды
water_ml = weight * 30
water_l = water_ml / 1000
water_norm = round(water_l, 1)

# Вывод
print(
    f"Имя: {user}, Возраст: {age}, ИМТ: {bmi_rounded}, "
    f"Рекомендованная норма воды в сутки: {water_norm} литров"
)
print(f"Расчёт завершён. Здоровья тебе, {user}.")
