from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

prompts = [
           "Create a realistic image of a traditional Tamil Nadu Pongal festival with a decorated Pongal pot, sugarcane, colourful kolam and people wearing traditional dresses.", 
           "Convert my Tamil Nadu Pongal festival image idea into a detailed JSON prompt. Include subject, environment, lighting, camera settings, style and aspect ratio.", 
           "Update the previous JSON prompt by changing only the time of day to sunset. Keep all other values unchanged."
           ]

for p in prompts:
 print(llm.invoke(p).content)