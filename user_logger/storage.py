FILE_NAME = "user_db.txt"


def save_user(name, age):
    with open(FILE_NAME, "a", encoding="utf-8") as f:
        f.write(f"{name},{age}\n")


def read_users() -> list[str]:
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        return []
