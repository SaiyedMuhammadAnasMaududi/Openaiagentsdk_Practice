from dataclasses import dataclass
from agents import Agent,Runner,AgentHooks
import asyncio
import datetime

from pydantic import BaseModel

## MODEL COnfiguration

modelagent=Agent(
    name="Chatting agnent",
    instructions="You are the agent that can answer any question, you are the best agent in the world",
    model="gpt-3.5-turbo", ##Model to use for the agent
)

##Context Explaination
##COntext is like the basic structure of info the agent would use while using any of the its part while working fom using itself to the Handsoff agents and the  tools as well,These context are assifned to the agent at the time of creation ,the context can be off any type required that they should follow the data basic data structure of python, mostly commoly best pracice for the conetx making is to use the pydantic model for the context as it will help in the validation of the data and also help in the type checking of the data, so that it can be used in the agent and its handsoff agents as well. using it rerequires the import BaseModel from python library pydantic.

#Creating the context for the agent

class Agencontext(BaseModel):
    switched_on:bool
    timing_on:datetime
    timing_off:datetime
    agent_name:str

@dataclass
class outputype():
    light_on:str
    lightoff:str    





#Defining output type 
#defined output type gives the output in the same structure defined as whether any class or other objcts of string, integer,list,distionary
# for example the above lihgt agent

#Then comes the handoffs to different agents
#agents will be created using class to explore the usecase and also the basic agent model classed agentwould be made


#CREATING AGENT USING CLASS

class myagent(Agent):
    def __init__(self,name):
        self.name=name
        self.instructions="You greet the user Politely"
    def __call__(self,input_text,cotext):
        print( f"Hello {input_text}, I’m {self.name}! Nice to meet you.")    

agent1=myagent("Greeting agent")
agent1.handoff_description="You greets the user "
#Normal agent
dimagent=Agent(
    name="Dimming Agent",
    instructions="You dims the light ",
    handoff_description="you dimmed the light if the uer asks for it"
    )
lightoff=Agent(
    name="Lights offs agent",
    instructions="You turned off the light",
    handoff_description="You turnes the light offf if user aks for it. "
)


light_agent=Agent[Agencontext](name="Light Agent",
    instructions="You are the agent that can control the light, you can turn on and off the light",
    context=Agencontext(switched_on=False, timing_on=datetime.now(), timing_off=datetime.now(), agent_name="Light Agent"),
    model="gpt-3.5-turbo",
    output_type=outputype,
    handoffs=[dimagent,lightoff,agent1])