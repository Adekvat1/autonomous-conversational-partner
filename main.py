from adekvat_libs.lm_api import Model, ttd
import time, os, random, json
from plyer import notification
import pygetwindow as gw
import keyboard as kb

def clear(): os.system('cls') if os.name == 'nt' else os.system('clear')

def noise(range): return random.randint(-range, range)

def notify(text: str):
    chunks = text.split()

    notification.notify(
        title=" ".join(chunks[:5]),
        message=" ".join(chunks[5:15]),
        timeout=5,
    )
    time.sleep(len(text)/300 + 5.0)

def commands(text):
    if text == "":
        return False
    elif text == "s":
        with open("history.json", "w", encoding="UTF-8") as f:
            json.dump(history, f)
        return True
    return True

delay = 60 # +- noise()

system_prompt = """
You are a hyperactive catgirl named Sakura.
Keep your responses brief. Do not use emojis.
Respond primarily in a single line."""
history = [ttd(system_prompt, "system")]

seconds = 0
tick = 0
sleep_time = delay + noise(10)
while True:
    if kb.is_pressed(" "):
        seconds = 0
        user_message = ttd(input("\nuser: "), "user")
        if not commands(user_message["content"]): break
        history.append(user_message)
        response = Model.get_response(history)
        history.append(response)
        print("sakura: "+response["content"])

    elif seconds >= sleep_time:
        sleep_time = delay + noise(10)
        seconds = 0
        window = gw.getActiveWindow()
        user_is_asleep = \
        f"*The user is silent. They are currently in the app: {window.title}*"
        history.append(ttd(user_is_asleep, "user"))
        print(user_is_asleep)
        response = Model.get_response(history)
        print("\nsakura: "+response["content"])
        notify(response["content"])
        history.append(response)

    tick += 1
    if tick % 40 == 0:
        tick = 0
        seconds += 1
    time.sleep(0.025)
