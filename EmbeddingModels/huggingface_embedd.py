from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()

embeddings=HuggingFaceEmbeddings(
  model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Default limit:", embeddings._client.max_seq_length)
embeddings._client.max_seq_length = 10

texts=[
  "you always looks good",
  "Dinner was soo spicy",
  "i love cricket",
  "i am getting tired"
]

vector2=embeddings.embed_documents(texts)

print(vector2)