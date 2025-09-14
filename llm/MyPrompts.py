# file of MyPrompts is on this Dir -> llm/prompts.py

import json
import os



# مسیر فایل‌ها
BASE_Directory = os.path.dirname(__file__)
PROMPT_DIRectory = os.path.join(BASE_Directory, "..", "prompts")
PROMPT_DIRectory = os.path.abspath(PROMPT_DIRectory)  # مسیر کامل و مطمئن

#مطمئن میخوام بشم
#print(f'it is the BASE_DIR : {BASE_Directory}')
#print(f'it is the masirrrr : {PROMPT_DIRectory}')

# بارگذاری system prompt
with open(os.path.join(PROMPT_DIRectory, "system_prompt.txt"), "r", encoding="utf-8") as oneFile:
    system_prompt = {"role": "system", "content": oneFile.read()}

# بارگذاری few-shot examples
with open(os.path.join(PROMPT_DIRectory, "examples.json"), "r", encoding="utf-8") as oneFile:
    creator_examples = json.load(oneFile)


"""system_prompt={}
creator_examples={}"""
"""system_prompt = {
    "role": "system",
    "content": "You are a helpful AI agent that operates in either Creator or Explorer mode..."
}

creator_examples = [
    {"role": "user", "content": "میخوام برم سفر"},
    {"role": "assistant", "content": "کجا میخوای بری؟"},
    {"role": "assistant", "content": "چقدر پول داری؟"},
    {"role": "assistant", "content": "چندروزه؟"}
]"""
