# important things to call LLM (base url, API key)
# two types of models(chat completion, response)
# tracing is the feature of openai sdk (not a feature of response api), tracing slows the response in application in production phase
# traces are the visualizations
# decorator(given function ma functionality add kr dete hai)
# Tool calling in agent (function define kro, decorator lagao
import asyncio
from agents import Agent, Runner, AsyncOpenAI, set_default_openai_client, set_tracing_disabled, OpenAIChatCompletionsModel, function_tool
#api_key = "AIzaSyDeRfmoa7B5_m2fxPa7KUxNG9Ev3fYb40Y"
#base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
model="gemini-2.5-flash"
external_client = AsyncOpenAI(
    base_url=base_url,
    api_key= api_key,
)
@function_tool#This decorator registers the function as a tool so the agent knows it can call it.
def multiplication(a: int, b: int):
    """Returns the multiplication of two numbers."""  #docsstring(function kis liye use ho ga, kya parameters use hon gein hum define krte hai)
    print("multiplication tool called...")#Just for debugging/logging, so you can see when the tool was used.
    return a*b
@function_tool
def addition(a: int, b:int):
    """returns the addition of two numbers."""
    print("Addition tool called..")
    return a+b
    
set_default_openai_client(external_client)
set_tracing_disabled(True)
model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client= external_client
)
# defining an agent
agent= Agent(
    name= "my-agent",
    instructions= "You are a math expert.You can perform addition and multiplication. use addition tool for adding two numbers and use multiplication tool to multiply two numbers.",
    model=model,
    tools=[multiplication,addition]# i just registered the tools here

)
async def main():
    result_addition=await Runner.run(
        starting_agent=agent, input="what is 2+2?"
    )
    print(result_addition.final_output)
    result_multiplication=await Runner.run(
        starting_agent=agent, input="what is 2*2?"
    )
    print(result_multiplication.final_output)
#main()
if __name__ == "__main__":
    asyncio.run(main())