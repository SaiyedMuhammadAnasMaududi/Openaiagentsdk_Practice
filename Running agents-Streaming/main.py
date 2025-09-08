# # 1. Using agent.run() (simplest)
# # Use when you have one agent and don’t need extra control.

# # result = await Homework_Helper.run("Who was the first president of the United States?")
# # print(result.final_output)
# # Pros: Quick and simple

# # Cons: Limited control (can’t easily manage multiple agents, hooks, or shared configs)

# # 2. Using Runner.run(agent, ...) (class method)
# # Shortcut for running a single agent.

# # python
# # Copy code
# # result = await Runner.run(Homework_Helper, "What is the meaning of life?")
# # print(result.final_output)
# # Creates a temporary Runner behind the scenes.

# # Useful for quick async calls.

# # Pros: No need to manually create Runner.

# # Cons: Less control over run configuration.

# # 3. Using an instance of Runner (full control)
# # Use when you have multiple agents or want hooks, contexts, configs.

# # python
# # Copy code
# # runner = Runner(agents=[Homework_Helper])
# # result = await runner.run("Explain quantum physics", context=my_context)
# # print(result.final_output)
# # Pros: Full control (hooks, model overrides, RunConfig, multiple agents)

# # Cons: A bit more setup.

# # RUNNING AGENT using Runner

# # There are 3 option via you can use Runnr class to run the Agent:

# #1)Runner.run(...)-->RunResult(we will cover after it)

# # 2)Runner_sync(...)-->RunResult

# #3)Runner.run_streamed(...)-->RunResultStreaming(We will cover after it)

# #PARAMETERS Required for the Run(),run_syc():

# #run(Agent,input,context,hooks,session)

# #Here:
# # Agent:THE agent you want to Run,

# # input:It is the question or task you aksed the agent for.

# # context:
# # It is the basic knowledge or the structure of informtion you want the agent to contain by heart and is passed to each and every of its component whether its tools,or sub agents.



# # Agent Loop (Some explaination of hooks as well):

# # The LLM produces its output.
# # If the LLM returns a final_output, the loop ends and we return the result.
# # If the LLM does a handoff, we update the current agent and input, and re-run the loop.
# # If the LLM produces tool calls, we run those tool calls, append the results, and re-run the loop.


# # when we call the agent with the input passed to it in .run() method : the agent verify the input first using the  input_guadrils along with the the tripped wire triggeed option and then alows the agent to run wo first examines whetther there  is a need for the tools using or not, handsoff rquired or not.then llm generates the output,the output generated would be by defalt as string but it can be structured using the castingfunction .final_outputas("the class you want to cast")


# #Hooks are special methods that let you run extra code automatically at certain moments in an agent’s lifecycle — for example, before the agent starts, after it finishes, or when an error happens.

# # Think of them like event listeners:

# # “When this happens → do that.”

# # Example uses:

# # Logging every time an agent runs.

# # Loading data before the agent starts.

# # Cleaning up resources after the run ends.

# # This can be done by inheriting the Agentshook class and over ride it method 

# #FOR Example:
# #  class my_agent(Agentshooks):
# #       def on_start(self):
# #        print("The agent starts here")
# #       def On_finish(self):
# #            print("Agents stop here")



# #Streaming:(use of run.streamed())

# # Streaming allows you to additionally receive streaming events as the LLM runs. Once the stream is done, the RunResultStreaming will contain the complete information about the run, including all the new outputs produced. You can call .stream_events() for the streaming events. Read more in the streaming guide.


# # Difference between Streaming and normal running of agent:


# #Running the agents using the streaming allows the agent output to be printed or in the for of tokens rather than waiting fo the complete output ,that enhancez the user experience as soon as the minimum amount of information agents got collected it shows it.
# # The Best example come here:
# #  is chatgpt or any chatbot as when we promt our query.Does it wait for the whole ansewr to be generated and then provide us?.

# #No, It provides us our answer as soon as it got the miimum of it collected


# #Running the agents using run() or run_sync() is the vice versa of Streaming option as it provide the whole answer altogether once it got ready.

# # DIFFERNCE IN CODE OUTPUT :
   
# # .run():

# #  result= await Runner.run(agent,"what is PIAIC")
# #  print(result.final_output)

# # run_sync():
# # result=  Runner.run_sync(agent,"what is PIAIC")
# #  print(result.final_output)

# # .run_streamed():
# # # EVENTS-DRIVEN_SYSTEM
# # # (RAW_Response_Stream_event)(Low level events that directly comes from the LLMs in the form of token and in OPENAIAPIResponse format, these allows only the user to se the text simultaneouly as the LLM generates it).
# # result= await Runner.run_streamed(agent,"what is PIAIC")
# #   for events in result.streamevents():
# #      if event.type == "raw_response_event" and isinstance(events.data,ResponseTextDeltaEvent):
# #        print(events.data.delta, end="",flush=True)

# # # RUN ITEMS(RunItemStreamEvents (tools calling ,tools outputmessage)) AND AGENTS(AgentsUpdatedStreamEvent) EVENTS:
# # #These are the high level events and this worrks when any of the full work got complted and the output is then  shown to the user .However<AgentsUpdatedStreamEvents works when any of the change in agent took place.

# #  async for event in result.stream_events():
# #         # We'll ignore the raw responses event deltas
# #         if event.type == "raw_response_event":
# #             continue
# #         # When the agent updates, print that
# #         elif event.type == "agent_updated_stream_event":
# #             print(f"Agent updated: {event.new_agent.name}")
# #             continue
# #         # When items are generated, print them
# #         elif event.type == "run_item_stream_event":
# #             if event.item.type == "tool_call_item":
# #                 print("-- Tool was called")
# #             elif event.item.type == "tool_call_output_item":
# #                 print(f"-- Tool output: {event.item.output}")
# #             elif event.item.type == "message_output_item":
# #                 print(f"-- Message output:\n {ItemHelpers.text_message_output(event.item)}")
# #             else:
# #                 pass  # Ignore other event types

# #     print("=== Run complete ===")


# # if __name__ == "__main__":
# #     asyncio.run(main())



# # RUN CONFIG


# # The run_config parameter lets you configure some global settings for the agent run:
    
# # 1)model: Allows setting a global LLM model to use, 2)irrespective of what model each Agent has.
# # 2)model_provider: A model provider for looking up model names, which defaults to OpenAI.
# # 3)model_settings: Overrides agent-specific settings. For example, you can set a global temperature or top_p.
# # 4)input_guardrails, output_guardrails: A list of input or output guardrails to include on all runs.
# # 5)handoff_input_filter: A global input filter to apply to all handoffs, if the handoff doesn't already have one. The input filter allows you to edit the inputs that are sent to the new agent. See the documentation in Handoff.input_filter for more details.
# # 6)tracing_disabled: Allows you to disable tracing for the entire run.
# # 7)trace_include_sensitive_data: Configures whether traces will include potentially sensitive data, such as LLM and tool call inputs/outputs.
# # 8)workflow_name, trace_id, group_id: Sets the tracing workflow name, trace ID and trace group ID for the run. We recommend at least setting workflow_name. The group ID is an optional field that lets you link traces across multiple runs.
# # 9)trace_metadata: Metadata to include on all traces.


# #Session Handling:
#     # Manual sesion handling:
    
#     # requirements:
#     # RunResultBase.to_input_list()


#     #     async def main():
#     #     agent = Agent(name="Assistant", instructions="Reply very concisely.")

#     #     thread_id = "thread_123"  # Example thread ID
#     #     with trace(workflow_name="Conversation", group_id=thread_id):
#     #         # First turn
#     #         result = await Runner.run(agent, "What city is the Golden Gate Bridge in?")
#     #         print(result.final_output)
#     #         # San Francisco

#     #         # Second turn
#     #         new_input = result.to_input_list() + [{"role": "user", "content": "What state is it in?"}]
#     #         result = await Runner.run(agent, new_input)
#     #         print(result.final_output)
#     #         # California

#     # SESSION HANDLING Automatically using Import
# inorder to do so:
     
#      from agents import SQLiteSession
    

#       session=SQLiteSession("session_id","optional:but it is the file wher you want your session details to be saved ;it could be any database file or any else storing capable of session history")
      
#     #   using session_id to maintain sessin convrstaions:
         
#         #  SessionAgent=Agent(name="Session agent",
#         #                     instructions="Dummy for showing context of session handling ")
#         #  result=Runner.run(SessionAgent,input="????",session=session)#defining sssion here is necessary
        
#         #    Now when the follow up question raised it will answer.


#     # MAINTAINING sessions  using Custom Session:
         
#          it would be done by making class for customsession but the main thing is that you didnot require to import sesson type from agents.memory because python works with ducktypig and if it sees same methods there it will retake it as the session and then the class of customsession would provide the blueprint for creating its instance but if you will inherit the session into your class it will show the error as the session is the Python protocol
#              (Ducktyping means overriding the same method in the any class making its same copy with diferent functionality but here  we would apply the same function inorder to make our purpose for it alived )
#         #   how it works ????


#             # from agents.memory import Session
#             # from typing import List

#              class MyCustomSession():
#             #     """Custom session implementation following the Session protocol."""

#             #     def __init__(self, session_id: str):
#             #         self.session_id = session_id
#             #         # Your initialization here

#             #     async def get_items(self, limit: int | None = None) -> List[dict]:
#             #         """Retrieve conversation history for this session."""
#             #         # Your implementation here
#             #         pass

#             #     async def add_items(self, items: List[dict]) -> None:
#             #         """Store new items for this session."""
#             #         # Your implementation here
#             #         pass

#             #     async def pop_item(self) -> dict | None:
#             #         """Remove and return the most recent item from this session."""
#             #         # Your implementation here
#             #         pass

#             #     async def clear_session(self) -> None:
#             #         """Clear all items for this session."""
#             #         # Your implementation here
#             #         pass

#             # # Use your custom session
#             # agent = Agent(name="Assistant")
#             # result = await Runner.run(
#             #     agent,
#             #     "Hello",
#             #     session=MyCustomSession("my_session")
#             # )

#                 # Above However u created uyours custom session it will still not work neither with saving the conversation or  retreiving it for fllowup question as it doesnot been provide with the functonality os getting or poping or adding items that why it WILL not save any convesatin however if we extend the class with sqlite and add funtionality in the methods it started some links with the default memory of SQLitesession
#                 # then it will work. 