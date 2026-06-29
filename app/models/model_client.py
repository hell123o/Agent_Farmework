from autogen_ext.models.openai import OpenAIChatCompletionClient

""" 
模型单独放在这里 

以后如果换成：
DeepSeek
Gemma
vLLM
OpenAI
... 
只改这里。
其他地方全部不用动。
"""
def create_model():
    return OpenAIChatCompletionClient(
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