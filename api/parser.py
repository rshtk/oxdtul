os.system(dl)
url = "https://api-prod-02.oxidesurvival.ru/client/players/search/v2?query="

with open("data/token", "r", encoding='utf-8') as fl:
    tk = fl.read()
    fl.close()

headers = {
    "user-agent": agent,
    "x-authorization": tk
}

#res = requests.get(url + name, headers=headers)


def pars_otd(user, us_file, url, headers):
    with open(f"{us_file}", "r", encoding='utf-8') as fl:
        for name in fl:
            res = requests.get(url + name.strip(), headers=headers)
            if res.text == '{"error":{"error":"SessionExpired"},"isSuccess":false}':
                print("Невалидный token Авторизации")
                print()
                input(" Нажмите Enter ")
                if oxdtul == kira_hello: print()

            if res.text == '{"result":{"players":[]},"isSuccess":true}':
                print(Fore.RED + "Propusk")

            else:
                dt = json.loads(res.text)['result']['players'][0][f'{user}']

                with open("logs/parsing.txt", "a", encoding='utf-8') as file:
                    file.write(f"{dt}\n")
                    print(Fore.YELLOW + f"ID {dt} Записан")

        fl.close()
        file.close()
        input("[Нажмите Enter]")
                    

                


def pars(us_file, url, headers):
    with open(f"{us_file}", "r", encoding='utf-8') as fl:
        for name in fl:
            res = requests.get(url + name.strip(), headers=headers)
            if res.text == '{"error":{"error":"SessionExpired"},"isSuccess":false}':
                print("Невалидный token Авторизации")
                print()
                input(" Нажмите Enter ")
                if oxdtul == kira_hello: print()

            if res.text == '{"result":{"players":[]},"isSuccess":true}':
                print(Fore.RED + "Propusk")

            else:
                uid = json.loads(res.text)['result']['players'][0]['id']
                ds_name = json.loads(res.text)['result']['players'][0]['displayName']
                plt = json.loads(res.text)['result']['players'][0]['platform']
                lev = json.loads(res.text)['result']['players'][0]['level']
                lev_vip = json.loads(res.text)['result']['players'][0]['vipLevel']
                
                with open("logs/parsing.txt", "a", encoding='utf-8') as file:
                    file.write("-----------------------------\n")
                    file.write(f"ID: {uid}\n")
                    file.write(f"displayName: {ds_name}\n")
                    file.write(f"platform: {plt}\n")
                    file.write(f"level: {lev}\n")
                    file.write(f"level_VIP: {lev_vip}\n")
                    file.write("-----------------------------\n")

                print(Fore.YELLOW + f"ID {ds_name} Записан")

        fl.close()
        file.close()

        input("[Нажмите Enter]")


print(f"""
{Fore.YELLOW}
 █▀█ ▄▀█ █▀█ █▀ █▀▀ █▀█
 █▀▀ █▀█ █▀▄ ▄█ ██▄ █▀▄
{Fore.CYAN}

[1] Обычный Парсинг
[2] Запись Отдельного Значения
[3] Выход В Меню

""")

us = input(" [Выбор]> ")
if us == "1":
    print("[Введите Путь К Файлу С Именами Аккаунтов]")
    us_file = input(" Путь>")
    os.system(dl)
    pars(us_file, url, headers)

if us == "2":
    print()
    print("[Введите Путь К Файлу С Именами Аккаунтов]")
    us_file = input(" Путь>")
    print("""

    [id] ID Аккаунта
    [displayName] Имя Аккаунта

    """)
    user = input("Введите Обьект>")
    os.system(dl)
    pars_otd(user, us_file, url, headers)

    


