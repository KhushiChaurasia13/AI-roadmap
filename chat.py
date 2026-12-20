import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.environ["Groq_API_Key"])
MODEL = "openai/gpt-oss-120b"
msg = []

while True:
	sawal = input("Tum: ")
	if sawal == "exit": 
		break
	msg.append({"role":"user","content":sawal})
	jawab = client.chat.completions.create(
		model = MODEL,
		messages = msg,
	     )
	text = jawab.choices[0].message.content
	msg.append({"role":"assistant","content":text})
	print("AI: ",text)