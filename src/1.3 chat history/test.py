import os, json
messages = [
            {"role": "system", "content": "You are a helpful assistant. Be concise."}
        ]
if os.path.exists("history.json"):
    with open("history.json", "r") as history:
          messages.append(json.load(history))

print(messages)