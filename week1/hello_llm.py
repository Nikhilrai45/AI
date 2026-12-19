import os
from groq import Groq
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API ERROR!!")

client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"
role = "user"
prompt = "DO you know Narendra Modi"
message = {
    "role" : role,
    "content" : prompt
    
}
messages = [message]
response = client.chat.completions.create(model = model,messages = messages)
print(response)
answer = response.choices[0].message.content
print(answer)