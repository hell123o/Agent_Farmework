import asyncio

from app.factory.agent_factory import AgentFactory
from app.runtime.agent_runtime import ConversationManager

async def main():

    agent = AgentFactory.create_assistant()
    runtime = ConversationManager(agent)

    while True:

        user = input("User > ")

        if user == "exit":
            break

        result = await runtime.chat(user)
        print(result)

asyncio.run(main())