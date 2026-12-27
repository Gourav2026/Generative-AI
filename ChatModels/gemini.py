from dotenv import load_dotenv


load_dotenv()

from langchain.chat_models import init_chat_model

model= init_chat_model("google_genai:gemini-4-hydrogen")

response=model.invoke("what Machine learning ?")

print(response.content)
