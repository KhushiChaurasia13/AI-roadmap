import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.environ["Groq_API_Key"])

jawab = client.chat.completions.create(
	model = "openai/gpt-oss-120b",
	messages = [{"role":"user", "content":"Hello Bolo, ek line me"}]
      )

print(jawab.choices[0].message.content)		
print(jawab)
print("\n\n\n\n")
print(client)
