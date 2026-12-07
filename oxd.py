

import os
import time
import requests
import json
#import string


agent = "OXIDE/1239 CFNetwork/3826.400.120 Darwin/24.3.0"
rs_fl = ".py"

if os.name == "nt":
    os.system("title OXDTUL v1")
    dl = "cls"
    os.system("cls")
else:
    dl = "clear"
    os.system("clear")


class Fore:
    RED = "\033[91m"
    BOLD_RED = "\033[1;91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    RESET = "\033[0m"
    tlst = "\033[1;34m"


with open("data/token", "r", encoding='utf-8') as fl:
    tk = fl.read()
    fl.close()
    #session = tk[:3]
    #print()
    if tk[:3] == "tkn":
        xc = f"{Fore.YELLOW}[+]Valide"
    else:
        xc = f"{Fore.RED}[-] Novalid"






def oxd_mn():
    #xc = token()
    os.system(dl)
    print(f"""

{Fore.WHITE} ╔═══╦═╗╔═╦═══╦════╦╗─╔╦╗
{Fore.WHITE} ║╔═╗╠╗╚╝╔╩╗╔╗║╔╗╔╗║║─║║║
{Fore.WHITE} ║║─║║╚╗╔╝─║║║╠╝║║╚╣║─║║║
{Fore.RED} ║║─║║╔╝╚╗─║║║║─║║─║║─║║║─╔╗
{Fore.RED} ║╚═╝╠╝╔╗╚╦╝╚╝║─║║─║╚═╝║╚═╝║
{Fore.RED} ╚═══╩═╝╚═╩═══╝─╚╝─╚═══╩═══╝
{Fore.tlst}
{Fore.YELLOW}   Dev by @kirqof
   Token: {xc}
{Fore.MAGENTA}
 [1] Получить top Игроков
 [2] Получить Список Servers
 [3] Получить Cписок Shop
 [4] Поиск Игроков
 [5] Mass Отправка friend Заявок
 [6] Парсер Аккаунтов

{Fore.BLUE} [99] Inject Token
 
 """)
    us = input(Fore.RED + "  [Выбор]> ")

    if us == "99":
        with open(f"api/inject_tk{rs_fl}", "r", encoding="utf-8") as f:
            exec(f.read())

    if us == "0":
        us_exit = "kill"
        os.system(dl)
        print("[+] KILLED OXDTUL")
        return us_exit
        

    if us == "1":
        with open(f"api/top_pl{rs_fl}", "r", encoding="utf-8") as f:
            exec(f.read())

    if us == "2":
        with open(f"api/servers{rs_fl}", "r", encoding="utf-8") as f:
            exec(f.read())

    if us == "3":
        with open(f"api/shop{rs_fl}", "r", encoding="utf-8") as f:
            exec(f.read())

    if us == "4":
        with open(f"api/search{rs_fl}", "r", encoding="utf-8") as f:
            exec(f.read())

    if us == "5":
        with open(f"api/mass_fr{rs_fl}", "r", encoding="utf-8") as f:
            exec(f.read())

    if us == "6":
        with open(f"api/parser{rs_fl}", "r", encoding="utf-8") as f:
            exec(f.read())

    


    



while True:
    print()
    #if 2>1:
    try:
        cl = oxd_mn()
        if cl == "kill": break; exit
    except:
        print()







