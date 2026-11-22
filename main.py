import random

NAME = "Верховний Генерал Качковський"
STYLE = "смішний"

GREETINGS = [
    "Привіт-привіт! Мені приємно!",
    "Нарешті ти тута братанчик, без розмови було скучнооо.",
    "Вітаю! Допомога вже до тебе летить.",
]
MOTIVATION = [
    "Кожна качка колись була людиною. Ти вже на шляху",
    "Помилка — це не провал, а підказка. Спробуй ще раз",
    "Маленький крок щодня — і за місяць ти побачиш у собі качку Pro.",
]
JOKES = [
    "Баг — це не помилка, а фішка!",
    "Заходить качка в аптеку і питає: «У вас є бальзам для губ? Тільки запишіть на мій дзьоб».",
]

def get_response(user_text):
    text = user_text.lower()

    if "привіт друже" in text:
        return random.choice(GREETINGS)
    if "шо ти голова?" in text:
        return "Займаюся важливими справами. А в тебе як?"
    if "мотивуй мене" in text:
        return random.choice(MOTIVATION)
    if "розсміши мене" in text:
        return random.choice(JOKES)
    return "такої фігні я ше не чув,але завдяки твоїм тупим словам я щось вивчу!"





def main():
    print(f"{NAME}: Привіт! Я твій {STYLE} помічник.")
    print("(напиши «вихід», щоб завершити)")
    while True:
        user_text = input("Ти: ").lower()

        if user_text == "Вихід":
            print(f"{NAME} :Бувай друже!")
            break
        print(f"{NAME}: {get_response(user_text)}")


if __name__ == "__main__":
    main()


#end


print(f"{NAME}: Привіт! Я твій {STYLE} помічник.")
print("(напиши «вихід», щоб завершити)")

while True:
    user_text = input("Ти: ").lower()

    if user_text == "Вихід":
        print(f"{NAME} :Бувай друже!")
        break
