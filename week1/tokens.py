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
prompt1 = "Hi"
prompt2="Tell me about Narendra Modi in 100 words"
prompt3 = "Write an essay on Maachine learning under 1000 words"
prompts = [prompt1,prompt2,prompt3]
for prompt in  prompts:
    message = {
    "role" : role,
    "content" : prompt
    }
    messages = [message]
    response = client.chat.completions.create(model = model,messages = messages,max_tokens=5000)
    usage  = response.usage
    print(f"Prompt {prompt} --> Your token:{usage.prompt_tokens} Completion_tokens :{usage.completion_tokens} Total tokens: {usage.total_tokens} Finish Reason:{response.choices[0].finish_reason}")


