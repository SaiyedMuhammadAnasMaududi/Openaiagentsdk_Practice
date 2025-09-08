from sqlite3 import Date
from agents import (
    Agent, Runner, AgentHooks, input_guardrail, HandoffInputFilter, 
    HandoffInputData, HandoffCallItem, HandoffOutputItem, 
    OpenAIChatCompletionsModel, FunctionTool, ToolsToFinalOutputResult, 
    set_tracing_disabled, function_tool, RunContextWrapper
)
from openai import AsyncOpenAI
from dotenv import load_dotenv
import os
import asyncio
from pydantic import BaseModel

set_tracing_disabled(True)
load_dotenv()

# ---- 1. Schema define karna ----
class info(BaseModel):
    city: str
    country: str
    date: str


# ---- 2. Normal FunctionTool ----
def get_weather(ctx, args) -> str:
    res = info.model_validate_json(args)
    print("using tool to get weather:")
    return f"The weather in {res.city} is Sunny 30°C."

weather_tool = FunctionTool(
    name="get_weather",
    description="Get current weather for a location",
    params_json_schema=info.model_json_schema(),
    on_invoke_tool=get_weather
)


# ---- 3. Final output function ----
def my_tools_to_final_output(tool_name: str, tool_output: str):
    anas = f"Final Answer from tool '{tool_name}': {tool_output}"
    return ToolsToFinalOutputResult(
        is_final_output=True,
        final_output=anas
    )


# ---- 4. Client init ----
client = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url=os.getenv("BASE_URL")
)


# ---- 5. function_tool with strict schema ----
class UpdateInfoArgs(BaseModel):   # yahan dict ki jagah model use karna zaroori hai
    city: str
    country: str
    date: str

@function_tool
def update_info(ctx: RunContextWrapper[info], args: UpdateInfoArgs) -> str:
    """This tool updates the context info with city, country, and date."""
    res = args
    print("updating info:")
    ctx.context.city = res.city
    ctx.context.country = res.country
    ctx.context.date = res.date
    return f"Info updated to city: {res.city}, country: {res.country}, date: {res.date}"


# ---- 6. Agent ----
agent = Agent(
    name="WeatherAgent",
    instructions=(
        "You are the agent that provides weather information based on user queries. "
        "Use the get_weather tool to fetch current weather details for a specified location. "
        "If the user provides new location details, use the update_info tool to update the context "
        "before fetching the weather."
    ),
    tools=[weather_tool, update_info],
    tool_use_behavior=my_tools_to_final_output,
    model=OpenAIChatCompletionsModel(
        openai_client=client,
        model="gemini-2.0-flash"
    )
)


# ---- 7. Runner ----
async def main():
    user_input = ""   # pehle empty input bhejna hai
    while True:
        result = await Runner.run(
            starting_agent=agent,
            input=user_input,
            context=info(city="", country="", date="")
        )
        print(result.final_output)

        user_input = input("Enter your query: ")

asyncio.run(main())
