import random
import time
from datetime import datetime

NAME = "Верховний Генерал Качковський"
DELAY = 0.02

TOPICS = {
    "exit": ["вихід", "стоп", "чао какао", "бай бай"],
    "help": ["допомога", "help", "що вмієш", "покажи свою майстерність"],
    "greetings": ["привіт", "вітаю", "здоров", "ку"],
    "time": ["яка година підскажи", "час", "яка дата сьогодні", "скільки часу"],
    "date": ["дата", "яке число", "яка дата сьогодні", "день"],
    "joke": ["жарт", "пожартуй", "пожартуй дуже смішно", "розсміши"],
    "quote": ["цитата", "мудрість", "порада", "гайд"],
    "weather": ["погода", "дощ", "сонце", "вітер"],
    "games": ["гра", "ігри", "пограти", "геймінг"],
    "food": ["їжа", "їсти", "голодний", "раціон"],
}



GREETINGS = {
    "бадьорий": ["Привіт! Ну що почнемо?", "Вітаю! Вперед до діла!"],
    "cпокійний" :["Привіт.Я слухаю.", "Добрий день"],
    "веселий":["Хей-хей! Привіт!", "Привіт! Анекдот?"],
    "командирський": ["Рівняйсь! Струнко! Доповідай обстановку.", "Здоров'я бажаю! Готовий до виконання завдань."],
    "сонний": ["Пррривіт... *позіхає*... Щось термінове?", "Доброго... ранку... чи вже вечір?"]
}

JOKES = [
    "Баг — це не помилка, а фішка!",
    "Заходить качка в аптеку і питає: «У вас є бальзам для губ? Тільки запишіть на мій дзьоб».",
    "Товаришу генерал, на нас напали! — Спокійно, це просто баг у матриці, зараз перезавантажу .",
    "Чому качка перейшла дорогу? Бо отримала наказ від Верховного Генерала Ємця Матвія!",
    "У нашому штабі немає паніки, є лише несподівані сюжетні повороти в коді."
    " Мій улюблений тактичний маневр — стратегічний відступ до холодильника.",
]

QUOTES = [
    "помилка - це не провал, а лише підказка",
    "маленький крок щодня - це вже рух вперед!",
]

GAMES = [
    "Головне мати високий фпс та реакцію",
    "Головне у грі — правильна стратегія та вчасне збереження",
    "Час пройти пару місій на максимальній складності",
]

FOOD = [
    "Бойовий раціон генерала: гречка, курка та міцний чай типу чіфіра",
    "Без палива техніка не їде,  Час підкріпитися ",
    "Рекомендую щільний обід для відновлення енергії "
]
WEATHER = ["Сонячно,+ 21","Хмарно, + 15", "Дощ, +13"]

MOOD = random.choice(list(GREETINGS))

def say(text):
    if MOOD == "сонний":
        current_delay = 0.07
    elif MOOD in ["бадьорий", "командирський"]:
        current_delay = 0.01
    else:
        current_delay = DELAY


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

def do_games():
    return random.choice(GAMES)

def do_food():
    return random.choice(FOOD)

def do_joke():
    return random.choice(JOKES)

def do_quote():
    return random.choice(QUOTES)

def do_date():
    return "Сьогоднішня дата: " + datetime.now().strftime("%d.%m.%Y")

def do_weather():
    return "Навчальний прогноз: " + random.choice(WEATHER)

def do_help():
    return "Вмію: привіт, час, погода, жарт, цитата, їжа, ігри, вихід."

ACTIONS = {
    "greetings": do_greetings,
    "time": do_time,
    "date": do_date,
    "joke": do_joke,
    "quote": do_quote,
    "games": do_games,
    "food": do_food,
    "weather": do_weather,
    "help": do_help,

}

def main():
    say(f"Привіт,Я {NAME}, Настрій дня {MOOD}.")
    say("Напиши <<допомога>>, щоб побачити команди.")
    while True:
        user_text = input("Ти :")
        topic = analyze(user_text)
        if topic == "exit":
            say("До зустрічі!")
            break
        action = ACTIONS.get(topic)
        if action:
            say(action())
        else:
            say("Цього я ще на навчився. Напиши <<допомога>>.")

if __name__ == "__main__":
     main()


