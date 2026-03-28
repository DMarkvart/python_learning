from os import name

name = input("Как тебя зовут?")
age = int(input("Укажи свой возраст: "))

print(f"Привет, {name}! Тебе {age} лет.")


if age >= 18:
    print("Добро пожаловать")

else:
    print("Доступ ограничен")
