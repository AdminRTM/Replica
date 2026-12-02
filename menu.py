import os
from colorama import Fore, Style
import time

from users import (
    user_choice,
    update_user,
    find_user,
    users,
)

from plan_mean import (
    ration_per_day,
    print_ration,
    calculator_calories_day,
    user_choice_ration
)


from products import (
    data_function,
    add_product,
    del_product,
    update_data_of_products,
    find_product,
    calories_on_portion,
)



def banner():
    """виводить банер програми"""
    print(Style.BRIGHT + Fore.GREEN + """
╔════════════════════════════════════════╗
║                                        ║
║     ЛАСКАВО ПРОСИМО В PLAN-EAT!        ║
║                                        ║
║  Ваш особистий помічник,               ║
║  у складанні раціону                   ║
║  Підрахунок калорій, білків,           ║
║  жирів та вуглеводів                   ║
║                                        ║
╚════════════════════════════════════════╝
"""+Style.RESET_ALL)



def menu_function():
    """Вивід функціональості програми та можливість вибрати потрібну функцію"""
    user_name = user_choice()
    time.sleep(1)
    flag = True
    while flag:
        os.system('cls')
        print(
            Style.BRIGHT+ '''
Функціональність ''',
Fore.WHITE + Style.DIM+"""
1.Профіль 
    1.1 Оновити данні про себе
    1.2 Отримати данні про іншого користувача 

2.План харчування 
    2.1 Отримати норму калорій на день 
    2.2 Переглянути пропонований раціон на день 
    2.3 Переглянути раціон на день за введеною кількістю калорій 
    
3.Переглянути загальний список продуктів та їх КБЖУ
    3.1 Додати продукт
    3.2 Видалити продукт
    3.3 Оновити данні про продукт
    3.4 Знайти данні про конкретний продукт
    3.5 Порахувати калорійність порції на продукт """,
Style.BRIGHT+'''\n 0. Вихід
        '''+Style.RESET_ALL)
        choice = input("введіть свій вибір")
        os.system('cls')
        match choice:
            case "1.1":
                update_user(user_name)
                input("натисніть Enter щоб продовжити")
            case "1.2":
                    find_user()
                    input("натисніть Enter щоб продовжити")
                    time.sleep(1)

            case "2.1":
                print(f"норма калорій на день :  {Fore.GREEN}{calculator_calories_day(user_name,users)}{Style.RESET_ALL}")
                input("натисніть Enter щоб продовжити")
                time.sleep(1)
            case "2.2":
                print_ration(ration_per_day(calculator_calories_day(user_name,users)))
                input("натисніть Enter щоб продовжити")
                time.sleep(1)
            case "2.3":
                print_ration(user_choice_ration())
                input("натисніть Enter щоб продовжити")
                time.sleep(1)

            case "3.1":
                data = data_function()
                add_product(*data)
                input("натисніть Enter щоб продовжити")
                time.sleep(1)
            case "3.2":

                del_product()
                input("натисніть Enter щоб продовжити")
                time.sleep(1)
            case "3.3":

                update_data_of_products()
                input("натисніть Enter щоб продовжити")
                time.sleep(1)
            case "3.4":

                find_product()
                input("натисніть Enter щоб продовжити")
                time.sleep(1)
            case "3.5":
                print(calories_on_portion())
                input("натисніть Enter щоб продовжити")
                time.sleep(1)
            case "0":
                break
            case _:
                continue