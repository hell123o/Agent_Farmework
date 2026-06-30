from autogen_agentchat.agents import AssistantAgent

from app.models.model_client import create_model
from app.prompts.prompt_loader import PromptLoader
from app.registry.tool_registry import ToolRegistry

from app.loader.tool_loader import ToolLoader

class AgentFactory:

    @staticmethod
    def create_assistant():

        model = create_model()
        
        ToolLoader.load()

        prompt = PromptLoader.load("assistant")

        return AssistantAgent(
            name="assistant",
            model_client=model,
            tools = ToolRegistry.all(),
            system_message=prompt,
        )