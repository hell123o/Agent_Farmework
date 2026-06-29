from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.agents import AssistantAgent
import asyncio
from datetime import datetime
from pathlib import Path

def get_time() -> str:
    """获取当前时间"""
    return str(datetime.now())

def calculator(expression: str) -> str:
    """计算数学表达式"""
    return str(eval(expression))

def read_file(path: str) -> str:
    """读取文件内容"""
    return Path(path).read_text(encoding="utf-8")

# 把Agent连接到模型
model_client = OpenAIChatCompletionClient(
    model="qwen3:8b",
    base_url="http://localhost:11434/v1",
    api_key="ollama",

    model_info={
        "vision": False,
        "function_calling": True,
        "json_output": True,
        "family": "qwen",
        "structured_output": True,
    },
)

# 创建一个Agent
agent = AssistantAgent(
    name="assistant",
    model_client=model_client,
    tools=[get_time,calculator,read_file],
)


async def main():
    result = await agent.run(task="读取 D:\Workspace\Agent_Farmework\README.md")
    print(result.messages[-1].content)

asyncio.run(main())