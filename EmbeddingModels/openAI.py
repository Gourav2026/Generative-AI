from dotenv import load_dotenv

load_dotenv()

from langchain_openai import OpenAIEmbeddings

embeddings=OpenAIEmbeddings(
  model="text-embedding-3-small",
  dimensions=64
)



vector= embeddings.embed_query("you are looking good.")

print(vector)



texts=[
  "you always looks good",
  "Dinner was soo spicy",
  "i love cricket",
  "i am getting tired"
]

vector2=embeddings.embed_documents(texts)

print(vector2)