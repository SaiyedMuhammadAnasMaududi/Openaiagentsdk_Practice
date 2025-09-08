from agents import Agent,Runner,InputGuardrail,OpenAIChatCompletionsModel,SQLiteSession, GuardrailFunctionOutput
from openai import AsyncOpenAI
from agents.exceptions import InputGuardrailTripwireTriggered
from pydantic import BaseModel
import asyncio

import os
from dotenv import load_dotenv
load_dotenv()
client=AsyncOpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url=os.getenv("OPENROUTER_BASEURL")
)
model="google/gemini-2.0-flash-exp:free"
print("API Key:", os.getenv("OPENROUTER_API_KEY"))
print("Base URL:", os.getenv("OPENROUTER_BASEURL"))

session = SQLiteSession("conversation_123")
## Input Guadril startup from the start of creating agent normally to some addditonal workby adding output type usinfg class specification then the creation of guadril function only enforce the guadril function to check the input in the main agent first before answering the prompt.
class Homework_Output(BaseModel):
    is_homework:bool
    reason:str

guadril_agent=Agent(
    name="Guadril Agent",
    instructions="check if the user is asking about homework",
    output_type=Homework_Output,
    
)

async def Homework_Guadril(ctx,agent,input_data):
    result=await Runner.run(guadril_agent,input_data,context=ctx.context)
    final_output=result.final_output_as(Homework_Output)
    return GuardrailFunctionOutput(
        output_info=final_output,
        tripwire_triggered=not final_output.is_homework
    )

historyagent=Agent(
    name="History Tutor",
    instructions="You are like the historytutor and know everything about the history, with your knowledge yu help the user in ther homework",
    handoff_description="Specialist agent for historical questions")

mathstutor=Agent(
    name="Maths tutor",
    handoff_description="Specilaised agent for maths queries",
    instructions="You are the best maths tutor and use your knowldege from every side to help user solve there difficulty in maths"
)

Homework_Helper=Agent(
    name="Homework_helper",
    instructions="You determine which agent to use based on the user's homework question",
    handoffs=[mathstutor,historyagent],
    input_guardrails=[
        InputGuardrail(guardrail_function=Homework_Guadril)],
        model=OpenAIChatCompletionsModel(model=model,openai_client=client)
    
)


async def main():
    # Example 1: History question
    try:
        result = await Runner.run(Homework_Helper, "who was the first president of the united states?",session=session)
        print(result.final_output)
    except InputGuardrailTripwireTriggered as e:
        print("Guardrail blocked this input:", e)

    # Example 2: General/philosophical question
    try:
        result = await Runner.run(Homework_Helper, "What is the meaning of life?",session=session)
        print(result.final_output)
    except InputGuardrailTripwireTriggered as e:
        print("Guardrail blocked this input:", e)

if __name__ == "__main__":
    asyncio.run(main())