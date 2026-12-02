from users.users_data import users
from tabulate import tabulate
from colorama import Fore, Style
from tqdm import tqdm
import time

def name_of_users():
    """Перевірка нікнейму користувача """
    name_user=input("введіть своє нікнейм \t").capitalize()
    for user in users:
        if name_user in user["name"]:
            print("такий користувач уже є в системі")
    return name_user

def data_user(name_user):
    """Запитує в користувача його данні"""
    gender = input("введіть вашу стать (ч/ж/не хочу вказувати \t").lower()
    goal = input("введіть вашу ціль використання програми (схуднення/"
                 "набір ваги/"
                 "підтримка ваги ) \t")
    flag=True
    while flag:
        try:
            password = int(input("введіть пароль \t"))
            age = int(input("введіть ваш вік \t"))
            weight = float(input("введіть вашу поточну вагу \t"))
            target_weight = float(input("введіть вашу цільову вагу \t"))
            time_goal = float(input("введіть бажаний час схудненя у тижнях \t"))
        except:
           print("сталася помилка , спробуйте ще раз ")
        else:
            flag = False
            return name_user,password,age,gender,weight,target_weight,time_goal,goal


def add_user(name_user,password,age,gender,weight,target_weight,time_goal,goal):
    """Додає користувача до системи """
    users.append({"name":name_user,"password":password,"age":age,"gender":gender,"weight":weight,
                  "target_weight":target_weight,"time_goal":time_goal,"goal":goal})


def user_choice():
    """Дає можливість вибрати користувача або створити нового"""
    flag = True
    while flag:
        print(Fore.WHITE + Style.DIM + """
Оберіть користувача або створіть нового:
1. 
    Марія
    Олександр
    Наталя
    Олена
    Іван
2. Створити нового користувача
""" + Style.RESET_ALL)

        choice = input("Введіть свій вибір (ім'я / 2): \t").capitalize()
        if choice in [u["name"] for u in users]:
            for i in users:
                if i["name"] == choice:
                    while True:
                        try:
                            password_input = int(input("Введіть пароль (складається з цифр): \t"))
                        except:
                            print("можна вводити лише цифри")
                        else:
                            if password_input == i["password"]:
                                print(Fore.GREEN + f"Вхід в користувача {choice} успішно виконано" + Style.RESET_ALL)
                                return choice
                            else:
                                print(Fore.RED + "Неправильний пароль. Спробуйте ще раз." + Style.RESET_ALL)

        elif choice == "2":
            name_user = name_of_users()
            data = data_user(name_user)

            print(Fore.CYAN + "Створюємо нового користувача..." + Style.RESET_ALL)
            for _ in tqdm(range(50), desc="Обробка", ncols=70):
                time.sleep(0.01)

            add_user(*data)
            print(Fore.GREEN + Style.BRIGHT + f"Користувач {name_user} успішно створений!" + Style.RESET_ALL)
            return name_user

        else:
            print(Fore.RED + "Користувач не знайдений. Спробуйте ще раз." + Style.RESET_ALL)


def update_user(name_user):
    """Оновлення даних користувача"""
    flag = True
    while flag:
        update_data_user = input(
            "введіть що саме хочете змінити "
            "(password,age,gender,weight,target_weight,time_goal,goal): \t"
        )

        update = input("введіть нове значення: \t")

        for user in users:
            if user["name"] == name_user:
                try:
                    int_fields = ['age', 'weight', 'time_goal', 'target_weight']
                    if update_data_user in int_fields:
                        update = int(update)
                except ValueError:
                    print("ви ввели неправильне значення, спробуйте ще раз")


                user[update_data_user] = update
                print("Дані успішно оновлено ")
                flag = False



def find_user():
    """Пошук користувача за іменем"""
    user = input("введіть ім'я користувача про якого вивести данні \t").capitalize()
    for i in users:
        if user == i["name"]:
            filtered = {k: v for k, v in i.items() if k != "password"}
            print(tabulate(filtered.items(), tablefmt="fancy_grid"))
            break
    else:
        print(Fore.RED +"такого користувача немає в системі"+Style.RESET_ALL)

if __name__ == '__main__':
    find_user()
