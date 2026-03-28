name = input("Как тебя зовут? ")

try:

    age = int(input("Укажи свой возраст: "))
except:
    print("Введи еще раз возраст ")
    age = int(input("Укажи свой возраст: "))

print(f"Привет, {name}! Тебе {age} лет.")

if age >= 18:
    print("Добро пожаловать")

else:
    print("Доступ ограничен")
