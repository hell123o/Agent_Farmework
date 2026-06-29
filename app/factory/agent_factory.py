from autogen_agentchat.agents import AssistantAgent

from app.models.model_client import create_model
from app.prompts.prompt_loader import PromptLoader

from tools.time_tool import get_time
from tools.calculator import calculator
from tools.file_tool import read_file


class AgentFactory:

    @staticmethod
    def create_assistant():

        model = create_model()

        tools = [
            get_time,
            calculator,
            read_file,
        ]

        prompt = PromptLoader.load("assistant")

        return AssistantAgent(
            name="assistant",
            model_client=model,
            tools=tools,
            system_message=prompt,
        )