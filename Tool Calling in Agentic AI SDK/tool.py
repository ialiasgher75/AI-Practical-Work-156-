"""from agents import Agent, Runner
from main import config
agent = Agent(
name = 'General Agent',
instructions = "You are a helpful assistant. Your task is to help to user with their queries."
)
result = Runner.run_sync(
    agent,
#"Who is the founder of Pakistan?",
#"What is the national animal of pakitan?",
"Who is Allama Iqbal?",
run_config = config
)
print(result.final_output)
"""


import asyncio
from dataclasses import dataclass
from agents import Agent, Runner, function_tool, RunContextWrapper
from main import config

# 1. Define the Context Data Structure
@dataclass
class UserInfo:
    name: str
    uid: int

# 2. Define the Tool
@function_tool
async def fetch_user_age(wrapper: RunContextWrapper[UserInfo]) -> str:
    # This accesses the "Local Context" passed during the run
    return f"User {wrapper.context.name} he is 22 years old."

# 3. Define the Main Logic
async def main():
    # Create the local context data
    user_info = UserInfo(name="Ali Asgher", uid=66)

    # Define the Agent (using UserInfo as the context type)
    agent = Agent[UserInfo](
        name="Assistant",
        instructions="Use the `fetch_user_age` tool to get the user's name and age.",
        tools=[fetch_user_age]
    )

    # Run the Agent with the context
    result = await Runner.run(
        starting_agent=agent,
        input="What is the age of the user?",
        context=user_info,
        run_config=config
    )

    print(result.final_output)

# 4. Execute the Program
if __name__ == "__main__":
    asyncio.run(main())