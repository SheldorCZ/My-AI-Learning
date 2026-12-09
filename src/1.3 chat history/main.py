import os, json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENROUTER_API_KEY"), base_url="https://openrouter.ai/api/v1",)

def chat():
    # The conversation history. System message goes first.
    messages = [
            
        ]
    if not os.path.exists("history.json") or os.path.getsize("history.json") == 0:
        with open("history.json", "w") as history:
                 json.dump([{"role": "system", "content": "You are a helpful assistant. Be concise."}], history, indent=2)
    if os.path.exists("history.json"):
        with open("history.json", "r") as history:
          messages.extend(json.load(history))
   
    print("Chat started. Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "quit":
            break
        if not user_input:
            continue

        # 1. Append the user's message to history.
        messages.append({"role": "user", "content": user_input})

        # 2. Send the full history to the API.
        response = client.chat.completions.create(
            model=os.getenv("FREE_MODELS"),
            messages=messages
        )

        reply = response.choices[0].message.content

        # 3. Append the model's reply to history.
        messages.append({"role": "assistant", "content": reply})

        with open("history.json", "w", encoding="utf-8") as history:
            json.dump(messages, history, indent=2)

        print(f"\nAssistant: {reply}\n")

if __name__ == "__main__":
    chat()