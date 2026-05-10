from agents import Agent, AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig, Runner
from dotenv import load_dotenv
import os

load_dotenv(override=True)

openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
#check if the API key is present; if not, raise an error
if not openrouter_api_key:
 raise ValueError ("OPENROUTER_API_KEY is not set. Please ensure it is defined in your .env file.")

#Reference: https://ai.google.dev/gemini-api/docs
external_client = AsyncOpenAI(
api_key=openrouter_api_key,
base_url="https://openrouter.ai/api/v1"
)
model = OpenAIChatCompletionsModel(
model = "google/gemini-2.0-flash-001",
openai_client = external_client
)
config = RunConfig(
model=model,
model_provider = external_client,
tracing_disabled = True
)

