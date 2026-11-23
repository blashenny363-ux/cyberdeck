import urllib.request
import json
import os
from colorama import init, Fore, Style

init(autoreset=True)


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def search_number():
    clear_screen()
    phone = input("Введите номер телефона -> ").strip()
    if not phone:
        input("Нажмите Enter для выхода...")
        return
    getInfo = "https://htmlweb.ru/geo/api.php?json&telcod=" + phone
    try:
        with urllib.request.urlopen(getInfo) as response:
            infoPhone = json.load(response)
    except Exception as e:
        print(f"\n[!] Ошибка: {e}\n")
        input("Нажмите Enter для выхода...")
        return
    print()
    print(Fore.WHITE + f"Номер: +{phone}")
    print(Fore.WHITE + f"Страна: {infoPhone['country']['name']}")
    print(Fore.WHITE + f"Регион: {infoPhone['region']['name']}")
    print(Fore.WHITE + f"Округ: {infoPhone['region']['okrug']}")
    print(Fore.WHITE + f"Оператор: {infoPhone['0']['oper']}")
    print(Fore.WHITE + f"Континент: {infoPhone['country']['location']}")
    print(Fore.WHITE + f"Telegram: t.me/{phone}")
    print(Fore.WHITE + f"Viber: https://viber.click/{phone}")
    print(Fore.WHITE + f"WhatsApp: https://wa.me/{phone}")
    print()
    input("Нажмите Enter для выхода...")


if __name__ == "__main__":
    search_number()