os.system(dl)


with open("data/token", "r", encoding='utf-8') as fl:
    tk = fl.read()
    fl.close()


print(f"""
{Fore.BLUE}
━━━┳━━━┳━━━┳┓╋╋┏┳━━━┳━━━┳━━━┓
┃┏━┓┃┏━━┫┏━┓┃┗┓┏┛┃┏━━┫┏━┓┃┏━┓┃
┃┗━━┫┗━━┫┗━┛┣┓┃┃┏┫┗━━┫┗━┛┃┗━━┓
┗━━┓┃┏━━┫┏┓┏┛┃┗┛┃┃┏━━┫┏┓┏┻━━┓┃
┃┗━┛┃┗━━┫┃┃┗┓┗┓┏┛┃┗━━┫┃┃┗┫┗━┛┃
┗━━━┻━━━┻┛┗━┛╋┗┛╋┗━━━┻┛┗━┻━━━┛
{Fore.YELLOW}
""")

input("Нажмите Enter для вывода списка Серверов")
print("Загрузка...")

url = "https://api-prod-02.oxidesurvival.ru/client/servers/M7iLyu6VwWEojSz/v2?platform=Ios&language=ru"




headers = {
    "user-agent": agent,
    "x-authorization": tk
}


res = requests.get(url, headers=headers)
if res.text == '{"error":{"error":"SessionExpired"},"isSuccess":false}':
    print("Невалидный token Авторизации")
    print()
    input(" Нажмите Enter ")
    if oxdtul == kira_hello: print()
#print(res.text)
data = json.loads(res.text)
result = data.get("result", {})

def pars(result):
    for server in result.get("servers", []):
        print("-" * 35)
        print(f"Название:       {server.get('name', '-')}")
        print(f"Игроки:         {server.get('playerCount', '-')}/")
        print(f"Максимум PL     {server.get('maxPlayers', '-')}")
        print(f"Режим:          {server.get('gameMode', '-')}")
        print(f"Тип игры:       {server.get('gameType', '-')}")
        print(f"Тип вайпа:      {server.get('wipeType', '-')}")
        print(f"Следующий вайп: {server.get('nextWipeMessage', '-')}")
        print(f"Множитель:      {server.get('multiplier', '-')}")
        print(f"Платформы:      {', '.join(server.get('platforms', []))}")
        print(f"ID сервера:     {server.get('id', '-')}")

    print("Вывод успешно закончен!")
        

pars(result)

print()
input("Нажмите Enter")



