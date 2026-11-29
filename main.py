import random
import time
from datetime import datetime

NAME = "Верховний Генерал Качковський"
DELAY = 0.02

TOPICS = {
    "exit": ["вихід", "стоп", "чао какао", "бай бай"],
    "help": ["допоможи", "help", "що вмієш", "покажи свою майстерність"],
    "greetings": ["привіт", "вітаю", "здоров", "ку"],
    "time": ["яка година підскажи", "час", "яка дата сьогодні", "скільки часу"],
    "joke": ["жарт", "пожартуй", "пожартуй дуже смішно", "розсміши"],
    "quote": ["цитата", "мудрість", "порада", "гайд"],
    "weather": ["погода", "дощ", "сонце", "вітер"],
}

STYLE = "смішний"

GREETINGS = {
    "бадьорий": ["Привіт! Ну що почнемо?", "Вітаю! Вперед до діла!"],
    "cпокійний" :["Привіт.Я слухаю.", "Добрий день"],
    "веселий":["Хей-хей! Привіт!", "Привіт! Анекдот?"],
}

JOKES = [
    "Баг — це не помилка, а фішка!",
    "Заходить качка в аптеку і питає: «У вас є бальзам для губ? Тільки запишіть на мій дзьоб».",
]

QUOTES = [
    "помилка - це не провал, а лише підказка",
    "маленький крок щодня - це вже рух вперед!",
]

WEATHER = ["Сонячно,+ 21","Хмарно, + 15", "Дощ, +13"]

MOOD = random.choice (list(GREETINGS))

def say(text):
    print(f"{NAME}: ", end="")
    for ch in text:
        print(ch, end = "", flush=True)
        time.sleep(DELAY)
    print()

def analyze(user_text):
    text = user_text.lower()
    for topic, words in TOPICS.items():
        for word in words:
            if word in text:
                return topic
    return "unknown"
def do_greetings():
    return random.choice(GREETINGS[MOOD])

def do_time():
    return "Зараз " + datetime.now().strftime("%H:%M")

print (do_greetings)
print (do_time)
# def get_response(user_text):
#     text = user_text.lower()
#
#     if "привіт друже" in text:
#         return random.choice(GREETINGS)
#     if "шо ти голова?" in text:
#         return "Займаюся важливими справами. А в тебе як?"
#     if "мотивуй мене" in text:
#         return random.choice(MOTIVATION)
#     if "розсміши мене" in text:
#         return random.choice(JOKES)
#     return "такої фігні я ше не чув,але завдяки твоїм тупим словам я щось вивчу!"
#
#
# def main():
#     print(f"{NAME}: Привіт! Я твій {STYLE} помічник.")
#     print("(напиши «вихід», щоб завершити)")
#     while True:
#         user_text = input("Ти: ").lower()
#
#         if user_text == "Вихід":
#             print(f"{NAME} :Бувай друже!")
#             break
#         print(f"{NAME}: {get_response(user_text)}")
#
#
# if __name__ == "__main__":
#     main()
#
#
# #end
#
#
# print(f"{NAME}: Привіт! Я твій {STYLE} помічник.")
# print("(напиши «вихід», щоб завершити)")
#
# while True:
#     user_text = input("Ти: ").lower()
#
#     if user_text == "Вихід":
#         print(f"{NAME} :Бувай друже!")
#         break
