from random import choice
from .rations import (
    plan_1300_1500,
    plan_1500_2000,
    plan_2000_3000,
    plan_3000_plus
)
from users.users_data import users
from colorama import Fore , Style


def calories_for_maintenance(name_user):
    """підрахунок калорій для підтримки ваги"""
    for u in users:
        if u["name"] == name_user:
            calories_day = u["weight"] * 30
            return calories_day


def calories_for_excess(name_user):
    """підрахунок калорій для набору ваги """
    for u in users:
        if u["name"] == name_user:
            excess=u["target_weight"]-u["weight"]
            calories_excess = excess * 7700 / (u["time_goal"]*7)
            calories_day = u["weight"]*30 + calories_excess
            if calories_day > 3500:
                print("час за який ви хочете набрати замалий для обрахунку денної норми , \n "
                      "тому обрана максимальна норма для людини: 3500")
                return 3500
            else:
                return calories_day



def calories_for_emaciation(name_user):
    """підрахунок калорій для схуднення"""
    for u in users:
        if u["name"] == name_user:
            deficit = u["weight"]-u["target_weight"]
            calories_deficit = deficit * 7700 / (u["time_goal"]*7)
            calories_day = u["weight"]*30 - calories_deficit
            if calories_day <= 1200:
                print("час за який ви хочете схуднути замалий для обрахунку денної норми , \n "
                      "тому обрана мінімальна норма для людини: 1300")
                return 1300

            else:
                return calories_day



def calculator_calories_day(user_name,users):
    """підрахунок калорій на день """
    for u in users:
        for k,v in u.items():
            if v == "схуднення":
                result = calories_for_emaciation(user_name)
            elif v == "набір маси":
                result = calories_for_excess(user_name)
            else :
                result = calories_for_maintenance(user_name)
            return result


def ration_per_day(result):
    """Обирання потрібного раціону """
    if  1300<=result <= 1500:
        random_ration = choice(plan_1300_1500)
        return random_ration
    elif 1500 <result <= 2000:
        random_ration = choice(plan_1500_2000)
        return random_ration
    elif 2000<result<3000:
        random_ration = choice(plan_2000_3000)
        return random_ration
    elif 3000 < result <= 3500:
        random_ration = choice(plan_3000_plus)
        return random_ration
    else:
        return "введене вами значення поза межами норми "


def user_choice_ration():
    """"""
    flag = True
    while flag:
        try:
            calories = int(input("Введіть кількість калорій для перегляду раціону: \t"))
        except ValueError:
            print("Потрібно вводити лише цифри")
            continue
        else:
            flag = False
            return ration_per_day(calories)

def print_ration(ration):
    """вивід раціону за отриманим значенням """
    if isinstance(ration , str):
        print("введене вами значення поза межами норми \t")
    else:
        for meal in ration:
            for name, items in meal.items():
                print(Fore.YELLOW+Style.BRIGHT+f"{name}:"+Style.RESET_ALL)
                for item, kcal in items:
                    print(f" - {item}:" + Fore.GREEN + f"{kcal} ккал"+Style.RESET_ALL)






