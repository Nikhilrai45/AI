
# #system_role_code
# import os
# from groq import Groq
# from pathlib import Path
# from dotenv import load_dotenv
# load_dotenv()
# my_api_key = os.getenv("GROQ_API_KEY")
# if not my_api_key:
#     raise ValueError("API ERROR!!")

# client = Groq(api_key = my_api_key)
# model = "openai/gpt-oss-120b"
# role = "user"
# prompt = "I love you baby!"

# message_system={
#     "role":"system",
#     "content":"You are my girlfriend"
# }
# message = {
#     "role" : role,
#     "content" : prompt
    
# }

# messages = [message_system,message]
# response = client.chat.completions.create(model = model,messages = messages)
# print(response)
# print("###################################")
# answer = response.choices[0].message.content
# print(answer)

#temperation code[0,2]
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
prompt = "Suggest me a name for my food company in one word"

message_system={
    "role":"system",
    "content":"You are a brand manager who suggests name for my food company,name shoulbe in one word,answer in one word only"
}
message = {
    "role" : role,
    "content" : prompt
    
}

messages = [message_system,message]
response = client.chat.completions.create(model = model,messages = messages,temperature=1.5)
print(response)
print("###################################")
answer = response.choices[0].message.content
print(answer)