from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model("groq:openai/gpt-oss-120b")

messages = [
    ("system", "Answer in a single, clean plain-text paragraph. Do not use markdown, bullet points, headings, bold text, or tables."),
    ("user", "What is Machine Learning?")
]

response = model.invoke(messages)
print(response.content)
