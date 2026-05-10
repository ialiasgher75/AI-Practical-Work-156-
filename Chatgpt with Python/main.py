import os
from dotenv import load_dotenv
from typing import cast
import chainlit as cl
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, OpenAIProvider
from agents.run import RunConfig

load_dotenv(override=True)
gemini_api_key = os.getenv("OPENROUTER_API_KEY")

if not gemini_api_key:
    raise ValueError("OPENROUTER_API_KEY is not set. Please ensure it is defined in your .env file.")

@cl.on_chat_start
async def start():
    external_client = AsyncOpenAI(
        api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
       
    )

    model_instance = OpenAIChatCompletionsModel(
         model="google/gemini-2.0-flash-001",  # free model
         openai_client=external_client
        
    )

    provider_instance = OpenAIProvider(
        openai_client=external_client
    )

    config = RunConfig(
        model=model_instance,
        model_provider=provider_instance,
        tracing_disabled=True
    )

    cl.user_session.set("chat_history", [])
    cl.user_session.set("config", config)

    agent: Agent = Agent(
        name="Assistant",
        instructions="You are a helpful assistant.",
        model=model_instance
    )

    cl.user_session.set("agent", agent)
    await cl.Message(content="Hi I am Jarvis Your personal AI assitant! How can I help you today?").send()

@cl.on_message
async def main(message: cl.Message):
    msg = cl.Message(content="Thinking...")
    await msg.send()

    agent: Agent = cast(Agent, cl.user_session.get("agent"))
    config: RunConfig = cast(RunConfig, cl.user_session.get("config"))

    history = cl.user_session.get("chat_history") or []
    history.append({"role": "user", "content": message.content})

    try:
        print("\n[CALLING_AGENT_WITH_CONTEXT]\n", str(history).encode('utf-8', errors='replace').decode('utf-8'),"\n")

        result = await Runner.run(
            starting_agent=agent,
            input=history,
            run_config=config
        )

        response_content = result.final_output
        msg.content = response_content
        await msg.update()

        cl.user_session.set("chat_history", result.to_input_list())

        print(f"User: {message.content.encode('utf-8', errors='replace').decode('utf-8')}")
        print(f"Assistant: {response_content.encode('utf-8', errors='replace').decode('utf-8')}")

    except Exception as e:
        error_message = str(e).encode('utf-8', errors='replace').decode('utf-8')
    msg.content = f"Error: {error_message}"
    await msg.update()
    print(f"Error: {error_message}")