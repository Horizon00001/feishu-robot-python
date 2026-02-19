import requests
import os
import ai
#导入环境变量库
from dotenv import load_dotenv
#加载环境变量
load_dotenv()
#requests.get(webhook,headers={"message_type":"text"})
def send_message(content_text:str, webhook=os.getenv("FEISHU_WEBHOOK")) -> None:
    payload= {
        "message_type": "text",
        "content": {
                "text": f"{content_text}"
            }
    }
    requests.post(webhook,json=payload)
def main():
    send_message(f"{ai.get_response('你好')}")
if __name__ == "__main__":
    main()