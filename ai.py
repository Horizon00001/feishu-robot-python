from openai import OpenAI
import os
#导入环境变量库
from dotenv import load_dotenv
#加载环境变量
load_dotenv()
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL"),
)
def get_response(user_input: str) -> str:
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "你是一个专业的助手"},
            {"role": "user", "content": user_input}
        ]
    )
    return response.choices[0].message.content
