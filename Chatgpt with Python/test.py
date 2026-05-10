import asyncio
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, OpenAIProvider
from agents.run import RunConfig
from dotenv import load_dotenv
import os

load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")

async def test():
    external_client = AsyncOpenAI(
        api_key=gemini_api_key,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
    )

    model_instance = OpenAIChatCompletionsModel(
        model="gemini-2.0-flash",
        openai_client=external_client
    )

    provider_instance = OpenAIProvider(openai_client=external_client)

    config = RunConfig(
        model=model_instance,
        model_provider=provider_instance,
        tracing_disabled=True
    )

    agent = Agent(
        name="Assistant",
        instructions="You are a helpful assistant.",
        model=model_instance
    )

    try:
        result = await Runner.run(
            starting_agent=agent,
            input="hi",
            run_config=config
        )
        print("SUCCESS:", result.final_output)
    except Exception as e:
        print("FULL ERROR:", repr(e))  # repr() shows the full raw error

asyncio.run(test())