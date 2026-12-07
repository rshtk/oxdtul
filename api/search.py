os.system(dl)
url = "https://api-prod-02.oxidesurvival.ru/client/players/search/v2?query="


with open("data/token", "r", encoding='utf-8') as fl:
    tk = fl.read()
    fl.close()


print(f"""
{Fore.MAGENTA}
┏━━━┳━━━┳━━━┳━━━┳━━━┳┓╋┏┓
┃┏━┓┃┏━━┫┏━┓┃┏━┓┃┏━┓┃┃╋┃┃
┃┗━━┫┗━━┫┃╋┃┃┗━┛┃┃╋┗┫┗━┛┃
┗━━┓┃┏━━┫┗━┛┃┏┓┏┫┃╋┏┫┏━┓┃
┃┗━┛┃┗━━┫┏━┓┃┃┃┗┫┗━┛┃┃╋┃┃
┗━━━┻━━━┻┛╋┗┻┛┗━┻━━━┻┛╋┗┛
{Fore.CYAN} 
""")

name = input("[Введите Имя Игрока]> ")


headers = {
    "user-agent": agent,
    "x-authorization": tk
}

res = requests.get(url + name, headers=headers)
if res.text == '{"error":{"error":"SessionExpired"},"isSuccess":false}':
    print("Невалидный token Авторизации")
    print()
    input(" Нажмите Enter ")
    if oxdtul == kira_hello: print()

profile_data = json.loads(res.text)
uid = json.loads(res.text)['result']['players'][0]['id']

if profile_data:
    os.system(dl)
    print()
    print (Fore.YELLOW + "Данные JSON:")
    print (f" =========== {name} =========== ")
    baza = (json.dumps(profile_data, indent=4, ensure_ascii=False))
    for i in baza:
        #time.sleep(0.01)
        print(i, end='', flush=True)


def fr(uid, headers):
    url = "https://api-prod-02.oxidesurvival.ru/client/players/friends/request"
    os.system(dl)
    print(Fore.GREEN)
    data = {"playerId": uid}
    res = requests.post(url, json=data, headers=headers)
    print("[Заявка Успешно Отправлена]")
    print()
    input(" [Нажмите Enter] ")
    


print(f"""
{Fore.RED}
 [1] Добавить {name} В Друзья
 [2] Выход В Меню

""")

us = input(" [Выбор]> ")
if us == "1":
    fr(uid, headers)






#uid = json.loads(res.text)['data']['userinfo']['uid']
