from agents import Agent, AsyncOpenAI, OpenAIChatCompletionsModel, Runner, set_tracing_disabled, set_default_openai_api, set_default_openai_client, function_tool
from agents.run import RunConfig
import asyncio
import os
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

gemini_api_key: str | None = os.environ.get("GEMINI_API_KEY")

set_tracing_disabled(disabled=True)

############ AGENT LEVEL ##########

# external_client = AsyncOpenAI(
#     api_key=gemini_api_key,
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
# )

# my_model = OpenAIChatCompletionsModel(
#     model="gemini-2.5-flash",
#     openai_client=external_client
# )

# agent = Agent(
#         name="my_agent",
#         instructions="You are a helpful math assistant.",
#         model=my_model
# )

# async def call_agent():
#     result: Runner = await Runner.run(agent, f"Why is maths important for AI Agents?")
#     print(result.final_output)

# asyncio.run(call_agent())



###########################################################################################
###########################################################################################
###########################################################################################
###########################################################################################


############ Runner LEVEL ##########

# external_client = AsyncOpenAI(
#     api_key=gemini_api_key,
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
# )

# my_model = OpenAIChatCompletionsModel(
#     model="gemini-2.5-flash",
#     openai_client=external_client
# )

# config: RunConfig = RunConfig(
#     model=my_model,
#     model_provider=external_client,
#     tracing_disabled=True
# )

# my_agent: Agent = Agent(
#     name="hammads_agent",
#     instructions="you only respond in urdu"
# )

# async def call_agent():
#     output = await Runner.run(
#         starting_agent=my_agent,
#         input="What is your name?",
#         run_config=config
# )
#     print(output.final_output)

# asyncio.run(call_agent())



###########################################################################################
###########################################################################################
###########################################################################################
###########################################################################################


############ Global LEVEL ##########

# external_client = AsyncOpenAI(
#     api_key=gemini_api_key,
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
# )   

# set_default_openai_api="chat_completions"
# set_default_openai_client=external_client

# agent: Agent = Agent(name="Assistant", instructions="You are a helpful assistant", model="gemini-2.0-flash")

# async def call_agent():
#     result: Runner = await Runner.run(agent, f"Why is maths important for AI Agents?")
#     print(result.final_output)

# asyncio.run(call_agent())



###########################################################################################
###########################################################################################
###########################################################################################
###########################################################################################


############ Tool Calling ##########

@function_tool
def add(a: int, b: int) -> int:
    print(f"\nAdding {a} and {b}")
    return a + b

@function_tool
def substract(a: int, b: int) -> int:
    print(f"\nSubstract {a} and {b}")
    return a - b


external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

my_model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)

agent = Agent(
        name="my_agent",
        instructions="You are a helpful math assistant that can solve math problems.",
        model=my_model,
        tools=[dhimaka, falana]
)

async def call_agent():
    result: Runner = await Runner.run(agent, f"What is 2 + 2 and 6 - 3")
    print(result.final_output)

asyncio.run(call_agent())
