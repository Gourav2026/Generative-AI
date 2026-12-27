from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model("groq:openai/gpt-oss-120b")

system_msg = ("system", "Answer in a single, clean plain-text paragraph. Do not use markdown, bullet points, headings, bold text, or tables.")
history = [system_msg]

while True:
    user_input = input("You : ").strip()
    if user_input == "0":
        break
    if user_input.lower() == "exit":
        # Reset the conversation to a fresh start
        history = [system_msg]
        print("Chat history cleared. Starting a new conversation.")
        continue

    history.append(("user", user_input))
    response = model.invoke(history)
    print("Bot :", response.content)
    history.append(("assistant", response.content))

