import asyncio

from app.factory.agent_factory import AgentFactory


async def main():

    agent = AgentFactory.create_assistant()

    while True:

        user = input("User > ")

        if user == "exit":
            break

        result = await agent.run(task=user)

        print(result.messages[-1].content)


asyncio.run(main())