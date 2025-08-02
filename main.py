from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, set_tracing_disabled
from agents.run import RunConfig
import asyncio

import os
from dotenv import load_dotenv, find_dotenv
load_dotenv(find_dotenv())

gemini_api_key: str | None = os.environ.get("GEMINI_API_KEY")

set_tracing_disabled(disabled=True)

# How to configure LLM Providers at different levels (Global, Run and Agent)?
# Agents SDK is setup to use OpenAI as default providers. When using other providers you can setup at different levels:

#     Agent Level
#     RUN LEVEL
#     Global Level

# We will always your Agent Level Configuration so each agent can use the LLM best fit for it.


############### THIS IS AGENT LEVEL ############ 
# external_client: AsyncOpenAI = AsyncOpenAI(
#     api_key=gemini_api_key,
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
# )

# my_model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
#     model="gemini-2.5-flash",
#     openai_client=external_client
# )

# async def call_agent():
#   agent = Agent(
#       name="my_agent",
#       instructions="You are a helpful math assistant.",
#       model=my_model
#   )
#   result: Runner = await Runner.run(agent, f"Why maths important for AI Agents")
#   print(result.final_output)

# asyncio.run(call_agent())




############### THIS IS RUN LEVEL ############ 
external_client: AsyncOpenAI = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

my_model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)

config = RunConfig(
    model=my_model,
    model_provider=external_client,
    tracing_disabled=True
)

agent: Agent = Agent(name="Assistant", instructions="You are a helpful assistant")
result: Runner = Runner.run_sync(agent, "How are you?", run_config=config)

print(result.final_output)
