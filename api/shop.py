url = "https://api-prod-02.oxidesurvival.ru/client/players/profile?fields=shop,iapOffers,flags,dailyShop,productListPath"
os.system(dl)



with open("data/token", "r", encoding='utf-8') as fl:
    tk = fl.read()
    fl.close()

print(f"""
{Fore.MAGENTA}
 ┏━━━┳┓╋┏┳━━━┳━━━┓╋╋┏━━━┳┓╋╋┏┓
 ┃┏━┓┃┃╋┃┃┏━┓┃┏━┓┃╋╋┃┏━┓┃┃╋╋┃┃
 ┃┗━━┫┗━┛┃┃╋┃┃┗━┛┃╋╋┃┃╋┃┃┃╋╋┃┃
 ┗━━┓┃┏━┓┃┃╋┃┃┏━━┛╋╋┃┗━┛┃┃╋┏┫┃╋┏┓
 ┃┗━┛┃┃╋┃┃┗━┛┃┃╋┏━━━┫┏━┓┃┗━┛┃┗━┛┃
 ┗━━━┻┛╋┗┻━━━┻┛╋┗━━━┻┛╋┗┻━━━┻━━━┛
 {Fore.GREEN}
""")

input("Нажмите Enter Для Получения Списка Shop")
print("Загрузка...")
print()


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

data = json.loads(res.text)
result = data.get("result", {})

def pars(result):
    print(f"Путь к каталогу: {result.get('productListPath', '-')}")
    print()

    for offer in result.get("iapOffers", []):
        print("-" * 35)
        print(f"ID:            {offer.get('id', '-')}")
        print(f"SKU:           {offer.get('sku', '-')}")
        print(f"Приоритет:     {offer.get('priority', '-')}")
        print(f"Повторяемый:   {offer.get('repeated', '-')}")
        print(f"Доступен:      {offer.get('canPurchase', '-')}")

        settings = offer.get("settings", {})
        if settings:
            print(f"Flow:          {settings.get('flow', '-')}")
            if "discount" in settings:
                print(f"Скидка:        {settings.get('discount', '-')}")

        if "availableUntil" in offer:
            print(f"Доступно до:   {offer.get('availableUntil', '-')}")
        if "remaining" in offer:
            print(f"Осталось:      {offer.get('remaining', '-')}/{offer.get('total', '-')}")

        time.sleep(0.01)

pars(result)
print()
input(" [Нажмите Enter]")


