from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

prompts = [
           "Write a short story about a robot learning to love.", 
           ]

for p in prompts:
 print(llm.invoke(p).content)