from openai import OpenAI
import re

def remove_think(text: str) -> str:
    return re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL).strip()

class Model:
    client = OpenAI(
        base_url="http://localhost:1234/v1",
        api_key="lm-studio"
    )
    def get_response(history: list[dict], temp=0.6):
        response = Model.client.chat.completions.create(
            model="local-model",
            messages=history,
            temperature=temp,
            reasoning_effort="medium"
        )
        text = response.choices[0].message.content
        text = remove_think(response.choices[0].message.content)
        message = {"role": "assistant", "content": text}
        return message

def ttd(text, role) -> dict: # text to dict
    return {"role": role, "content": text}

def test():
    system_prompt = ttd("Пиши кратко", "system")
    history = [system_prompt]
    while True:
        user_message = ttd(input("> "), "user")
        history.append(user_message)
        response = Model.get_response(history)
        history.append(response)
        print("assistant: " + response["content"])