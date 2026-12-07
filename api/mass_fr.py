os.system(dl)
url = "https://api-prod-02.oxidesurvival.ru/client/players/friends/request"

print(f"""
{Fore.RED}
╱╱╱╭╮╱╭╮╱╱╱╱╱╱╱╱╱╱╱╭╮
╱╱╭╯╰┳╯╰╮╱╱╱╱╱╱╱╱╱╱┃┃
╭━┻╮╭┻╮╭╋━━┳━━┳━━┳━╯┃
┃╭╮┃┃╱┃┃┃╭╮┃╭━┫┃━┫╭╮┃
┃╭╮┃╰╮┃╰┫╭╮┃╰━┫┃━┫╰╯┃
╰╯╰┻━╯╰━┻╯╰┻━━┻━━┻━━╯

[Обязательно Сохраните ID Пользователей В data/users.txt]
{Fore.GREEN}
""")


input(" [Нажмите Enter Запуска]")

with open("data/token", "r", encoding='utf-8') as fl:
    tk = fl.read()
    fl.close()


headers = {
    "user-agent": agent,
    "x-authorization": tk
}


with open("data/users.txt", "r", encoding='utf-8') as fl:
    for uid in fl:
        print(f" [Отправка Заявки]> {uid}")
        data = {"playerId": uid.strip()}

        res = requests.post(url, json=data, headers=headers)
        if res.text == '{"error":{"error":"SessionExpired"},"isSuccess":false}':
            print("Невалидный token Авторизации")
            print()
            input(" Нажмите Enter ")
            if oxdtul == kira_hello: print()

        if res.text == '{"isSuccess":true}':
            print(" [Заявка Успешно Отправлена]")

        if res.text == '{"error":{"error":"PS-034","errorMessage":"Player not found."},"isSuccess":false}':
            print("[-] Propusk")

        print(res.text)

        


print(Fore.YELLOW)
print('[Успешное Окончание Работы]')
print()
input("[Нажмите Enter]")


