from .products_data import products
from colorama import Fore, Style
from tabulate import tabulate

def data_function():
    """
    :return:   name,calories,protein,fat,carbs,portion_g
    """
    flag = True
    while flag:
        try:
            name = input("введіть назву продукту \t").capitalize()
            if name in products:
                print( "продукт уже є у списку")
                continue
            else:
                calories = int(input("Введіть калорійність продукту: \t"))
                protein = int(input("Введіть білкову цінність продукту: \t"))
                fat = int(input("Введіть жирову цінність продукту: \t"))
                carbs = int(input("Введіть вуглеводну цінність продукту: \t"))
                portion_g = int(input("Введіть грамовку продукту: \t"))
        except (NameError,ValueError):
            print("\nМожна вводити лише числа \nСпробуйте ще раз\n")
        else:
            flag = False
            return (name,calories,protein,fat,carbs,portion_g)


def add_product(name,calories,protein,fat,carbs,portion_g=100):
    """
        Додає новий продукт у словник products.
    Якщо продукт уже існує, повідомляє про це.
    :param calories: int
    :param protein: int
    :param fat: int
    :param carbs: int
    :param portion_g: int
    :return: products
    """
    products[name]={"kcal":calories,"protein":protein,
                         "fat":fat,"carbs":carbs,"portion_g":portion_g}
    print(Fore.GREEN+"продукт додано!"+Style.RESET_ALL)
    return products

def del_product():
    """Видаляє продукт за назвою """
    while True:
        name = input("введіть назву продукту \t").capitalize()
        if name in products:
            products.pop(name)
            print(Fore.RED + "продукт видалено" + Style.RESET_ALL)
            break
        else:
            print("продукт не є у списку")


def update_data_of_products():
    """
    Оновлює значення параметрів продукту
    (calories, protein, fat, carbs, portion_g)
    за назвою продукту.
    """
    name = input("введіть назву продукту \t").capitalize()
    if name not in products:
        print(f"Продукт '{name}' не знайдено.")
    else:
        while True:
            data = input("Введіть параметр для зміни (kcal/protein/fat/carbs/portion_g): \t").strip()
            if data not in products[name]:
                print("Невірний параметр. Спробуйте ще раз.")
                continue

            try:
                new_data = float(input("Введіть нове значення: \t"))
            except ValueError:
                print("Схоже, ви ввели не число. Спробуйте ще раз.")
                continue

            products[name][data] = new_data
            print(Fore.YELLOW+f"Значення '{data}' для продукту '{name}' оновлено на {new_data}"+Style.RESET_ALL)
            break

def find_product():
    """Пошук продукту за назвою"""
    name = input("введіть назву продукту: \t").strip()

    for product in products:
        if product.lower() == name.lower():
            data = [products[product]]

            print(
                tabulate(
                    data,
                    headers="keys",
                    tablefmt="fancy_grid"
                )
            )
            return

    print("продукт не знайдено")



def calories_on_portion():
    """розрахунок калорійності на порцію"""
    while True:
        product = input("Введіть назву продукту: \t").capitalize()

        if product in products:
            try:
                weight = int(input("Введіть вагу продукту (у грамах): \t"))
            except ValueError:
                return "Потрібно вводити лише числа"

            calories = ((weight * products[product]["kcal"])
                        / products[product]["portion_g"])

            return f"калорійність {product} на {weight}г : {calories} "
        else:
            return "Такого продукту немає у списку"


