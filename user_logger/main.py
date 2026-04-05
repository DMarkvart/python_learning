from storage import read_users, save_user
from utils import get_user_input, show_all_users


def main():
    name, age = get_user_input()
    save_user(name, age)
    print(f"✅ Пользователь {name} сохранён!\n")
    show_all_users(read_users())


if __name__ == "__main__":
    main()
