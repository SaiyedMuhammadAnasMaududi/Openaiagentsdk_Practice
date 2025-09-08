# from pydantic import BaseModel
# from typing import Any
# from agents import Agent, HandoffInputData,Runner, handoff,RunContextWrapper,SQLiteSession,run_demo_loop,set_tracing_disabled,OpenAIChatCompletionsModel
# from agents.extensions.models.litellm_model import LiteLLMModel


# from openai import AsyncOpenAI
# from agents.extensions import handoff_filters
# import asyncio
# import os
# from dotenv import load_dotenv
# load_dotenv()
# set_tracing_disabled(True)
# # api_key = os.getenv("GEMINI_API_KEY")
# # baseurl=os.getenv("BASE_URL")
# # if not api_key:
# #     raise ValueError("GEMINI_API_KEY environment variable is not set.")

# # client=AsyncOpenAI(
# #     api_key=api_key,
# #     base_url=baseurl
# # )
# helloagent=Agent(name="You greets the user")
# byeagent=Agent(name="You bye the user")
# class handoffvaliadtion(BaseModel):
#      reason:str
# def greet(ctx:RunContextWrapper[Any],input_data:handoffvaliadtion):
#     print("Hello agent used:")
# session=SQLiteSession("123")
# Model = "gemini-2.0-flash"
# mainagent=Agent(name="Main Agent",
#                             instructions="You are manager like asssitant whoeither hello or bye by the handsoff to the specified agent ",
#                             handoffs=[byeagent,handoff(helloagent,
#                                                         on_handoff=greet,
#                                                         input_type=handoffvaliadtion
#                                                         ,input_filter=handoff_filters.remove_all_tools,
#                                                         )],
#                                                         model=LiteLLMModel(
#         model="gemini/gemini-2.0-flash", 
#         api_key=os.getenv("GEMINI_API_KEY")
#     ))

#             #Extra list Comprehension(for creating the custumize input--filter)
# def input_filter(input_data:HandoffInputData)->HandoffInputData:
#                 input_data.items=[item for item in input_data.items if item["role"]=="user"][-2:]
#                 # first "item" it should be the valid python valid expression (mtlb ye k uss value ya data ka python defined names)
#                 # dusra item sirf ik variable hai jo input_data ke andar items ko iterate krny ke lye as a variable use hota hai
#                 # aur phir ahista ahista ye modified list bn jati hai
#                 return input_data        
# async def main():   
#     Input=input("How can i help you ?")
#     while True:
#         result=await Runner.run(mainagent,input=Input ,session=session)
#         print(result.final_output)
#         Input=input("How can i help you ?")


# asyncio.run(main())

from pydantic import BaseModel
from typing import Any
from agents import Agent,OpenAIChatCompletionsModel, HandoffInputData, Runner,RunResult, handoff, RunContextWrapper, SQLiteSession, set_tracing_disabled
from agents.extensions.models.litellm_model import LitellmModel
from openai import AsyncOpenAI
from agents.extensions import handoff_filters
import asyncio
import os
from dotenv import load_dotenv
import types

# Load environment variables
load_dotenv()
set_tracing_disabled(True)

# Agents
model="google/gemini-2.0-flash-001"
client=AsyncOpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url=os.getenv("OPENROUTER_BASE_URL"),
    )
helloagent = Agent(name="You greet the user",model=OpenAIChatCompletionsModel(
        openai_client=client,
        model=model,
        ))
byeagent = Agent(name="You say bye to the user",model=OpenAIChatCompletionsModel(
        openai_client=client,
        model=model,
        ))

# Handoff validation model
class handoffvaliadtion(BaseModel):
    reason: str

# Handoff callback
def greet(ctx: RunContextWrapper[Any], input_data: handoffvaliadtion):
    print("Hello agent used:")

# Session
session = SQLiteSession("123")
set_tracing_disabled(True)


# Main agent with LitellmModel
mainagent = Agent(
    name="Main Agent",
    instructions="You are a manager-like assistant who either says hello or bye by handing off to the specified agent.",
    handoffs=[
        byeagent,
        handoff(
            helloagent,
            on_handoff=greet,
            input_type=handoffvaliadtion,
            input_filter=handoff_filters.remove_all_tools,
        )
    ],
    model=OpenAIChatCompletionsModel(model=model,openai_client=client)
)

# Optional input filter (for custom filtering)
def input_filter(input_data: HandoffInputData) -> HandoffInputData:
    input_data.items = [item for item in input_data.items if item["role"] == "user"][-2:]
    return input_data

# 


async def main():
    Input = input("How can I help you? ")
    while True:
        result = await Runner.run(mainagent, input=Input, session=session)
        print(result.final_output)

        if isinstance(result, RunResult):
            print("\nNew items generated in this run:")
            print(result.new_items)

        Input = input("How can I help you? ")


# Run the program
asyncio.run(main())
