import os
import sys
from dotenv import load_dotenv
from openai import OpenAI, AuthenticationError, RateLimitError, OpenAIError

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

def main() -> None:
    if len(sys.argv) < 2:
        print('Usage: uv run main.py "Your question here"')
        sys.exit(1)

    question = sys.argv[1]
#Python vezme všechno, co jsi napsal za příkazem pro spuštění skriptu, rozseká to podle mezer (uvozovky udrží celý text pohromadě jako jeden prvek) a uloží to do obyčejného Python seznamu (list) s názvem sys.argv: 0 index nazev scriptu a 1 je samotny text


    try:

        response = client.chat.completions.create(#completions is cuz the ai used to just complete sentences
            # model=os.getenv("FAST_MODEL"),
            model= os.getenv("FREE_MODELS"),
            messages=[
                {"role": "user", "content": question}
            ],
        )
        print(response.choices[0].message.content)
        print(f"\nTokens used: {response.usage.total_tokens}")

    except AuthenticationError:
        print("Authentication error: invalid or missing OPENROUTER_API_KEY in your .env file.")
    except RateLimitError:
        print("Error: rate limit hit. Wait a moment and try again.")
    except OpenAIError as e:
        print(f"OpenAI API error: {e}")



if __name__ == "__main__":
    main()
# uv run main.py "What are three uses of LLMs in production software?"


# Ukazkovy kod
# import os
# from dotenv import load_dotenv
# from openai import OpenAI, AuthenticationError, RateLimitError, OpenAIError

# load_dotenv()

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# def ask(question: str) -> str:
#     """Send a single question to gpt-4o-mini and return the text reply."""
#     try:
#         response = client.chat.completions.create(
#             model="gpt-4o-mini",
#             messages=[{"role": "user", "content": question}]
#         )
#         return response.choices[0].message.content

#     except AuthenticationError:
#         raise RuntimeError("Invalid API key — check your .env file.")
#     except RateLimitError:
#         raise RuntimeError("Rate limit hit — wait a moment and retry.")
#     except OpenAIError as e:
#         raise RuntimeError(f"OpenAI error: {e}") from e


# if __name__ == "__main__"://bezi jen pri primem spusteni tohoto souboru main, kdybych naopak nekam importoval, tak se to nespusti, protoze __name__ nebude __main__
#     answer = ask("What is a token in the context of LLMs?")
#     print(answer)