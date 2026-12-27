from dotenv import load_dotenv


load_dotenv()

from langchain.chat_models import init_chat_model

model= init_chat_model("gpt-6.1-sol")

response=model.invoke("what Machine learning ?")

print(response.content)


