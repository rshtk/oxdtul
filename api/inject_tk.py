os.system(dl)

url = "https://api-prod-02.oxidesurvival.ru/client/players/profile?fields=friendships"

print(f"""
{Fore.YELLOW}
┏━━┳━┳┳┳━┳━┳┓┏━━┳━┳┓┏┳━┳━┳━━┓
┗┓┏┫┃┃┏┫┳┫┃┃┃┗┃┃┫┃┃┃┃┃┳┫┏┻┓┏┛
╋┃┃┃┃┃┗┫┻┫┃┃┃┏┃┃┫┃┃┣┫┃┻┫┗┓┃┃
╋┗┛┗━┻┻┻━┻┻━┛┗━━┻┻━┻━┻━┻━┛┗┛

""")

tk = input(" Введите Token>")

headers = {
    "user-agent": agent,
    "x-authorization": tk
}

res = requests.get(url, headers=headers)
if res.text == '{"error":{"error":"SessionExpired"},"isSuccess":false}':
    print(Fore.RED)
    print(" [-]Невалидный token Авторизации")
    print()
    input(" Нажмите Enter ")
    #os.remove("data/token")
    with open("data/token", "w", encoding='utf-8') as fl:
        fl.write("token")
        fl.close()


    if oxdtul == kira_hello: print()



with open("data/token", "w", encoding='utf-8') as fl:
    fl.write(tk)
    fl.close()
    print()
    print(" [=]Token Успешно Зашит")
    print()
    input("Нажмите Enter")


#ok

