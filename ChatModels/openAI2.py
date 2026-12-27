from dotenv import load_dotenv


load_dotenv()


# using model class


from langchain_openai import ChatOpenAI

model= ChatOpenAI(model="gpt-6.1-sol")

response=model.invoke("what Machine learning ?")

print(response.content)
