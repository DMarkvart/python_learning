from datetime import datetime


def get_current_year():
    return datetime.now().year


# запрашивает имя и год

def get_name() -> str:
    while True:
        name = input("Пожалуйста, введите свое имя ")
        if not name.strip():
            print("Имя не должно быть пустой строкой!")
            continue

        return name.strip()


def get_age() -> int:
    while True:
        try:
            birth_date = int(input("Пожалуйста, введите год рождения "))
        except ValueError:
            print("Год рождения должен быть введен числом")
            continue
        age = get_current_year() - birth_date
        if age < 0 or age > 120:
            print("Ошибка, год рождения должен быть между 0 и 120.")
            continue
        return age


def get_user_input() -> tuple[str, int]:
    name = get_name()
    age = get_age()
    return name, age


def show_all_users(users: list[str]) -> None:
    for user in users:
        name = user.strip().split(",")[0]
        age = user.strip().split(",")[1]
        print(f"Имя:{name}, возраст:{age}")
