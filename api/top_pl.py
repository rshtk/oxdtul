os.system(dl)


with open("data/token", "r", encoding='utf-8') as fl:
    tk = fl.read()
    fl.close()

print(f"""
{Fore.CYAN}
 ▀█▀ █▀█ █▀█ ░░░ █▀█ ▀▄▀ █ █▀▄ █▀▀
 ░█░ █▄█ █▀▀ ▄▄▄ █▄█ █░█ █ █▄▀ ██▄

""")

input("[Нажмите Enter Чтобы Вывести Cписок]")
print("Загрузка...")

url = "https://api-prod-02.oxidesurvival.ru/client/players/leaderboard/level"

headers = {
    "x-authorization": tk,
    "user-agent": agent
}


#hello world

res = requests.get(url, headers=headers)
#print(res.text)
if res.text == '{"error":{"error":"SessionExpired"},"isSuccess":false}':
    print("Невалидный token Авторизации")
    print()
    input(" Нажмите Enter ")
    if oxdtul == kira_hello: print()


data = json.loads(res.text)

result = data.get("result", {})


def pars(result):
    for player in result.get("top", []):
        profile = player.get("profile", {})
        print(Fore.YELLOW + "-" * 35)
        print(f"Место:       {player.get('rank', '-')}")
        print(f"Имя:         {player.get('displayName', '-')}")
        print(f"ID игрока:   {player.get('playerId', '-')}")
        print(f"Очки:        {player.get('score', '-')}")
        print(f"Уровень:     {profile.get('level', '-')}")
        print(f"Клан:        {profile.get('clanTag', '-')}")
        print(f"Платформа:   {profile.get('platform', '-')}")
        print(f"VIP уровень: {profile.get('vipLevel', '-')}")
        time.sleep(0.01)


def save_txt(result):
    print()
    try:
        os.remove("logs/top_players.txt")
    except:
        print()
    with open("logs/top_players.txt", "a", encoding='utf-8') as fl:
        for player in result.get("top", []):
            profile = player.get("profile", {})
            fl.write("-" * 35)
            fl.write(f"Место:       {player.get('rank', '-')}\n")
            fl.write(f"Имя:         {player.get('displayName', '-')}\n")
            fl.write(f"ID игрока:   {player.get('playerId', '-')}\n")
            fl.write(f"Очки:        {player.get('score', '-')}\n")
            fl.write(f"Уровень:     {profile.get('level', '-')}\n")
            fl.write(f"Клан:        {profile.get('clanTag', '-')}\n")
            fl.write(f"Платформа:   {profile.get('platform', '-')}\n")
            fl.write(f"VIP уровень: {profile.get('vipLevel', '-')}\n")
            time.sleep(0.01)
        fl.close()
        print()
        print("[Сохранено в папку logs]")
        print()
        input("[Нажмите Enter] ")


pars(result)




print(f"""

 [1] Сохранить LOG
 [2] Выход в меню

""")

us = input(" [Выбор]> ")
if us == "1":
    os.system(dl)
    save_txt(result)





            

    






