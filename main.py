from agents import Agent, Runner, function_tool
from Model_config import config
@ function_tool(
    name_override="Weather",
    description_override="Tell about weather"
)
async def fetch_weather(city:str)->str:
    """
    Fetch wether according to give location
    Args:
        location: location for gatting wether 
    """
    return f"Sunny Weather today in {city}!"

Weather_Agent=Agent(
    name="Wether_Agent",
    instructions="You are a helpful wether Assistant that provide answer to wether related Question ",
    tools=[fetch_weather],
    tool_use_behavior="stop_on_first_tool"
)
print("weather tool",Weather_Agent.tools[0])
result = Runner.run_sync(Weather_Agent,"what is weather today in karachi",run_config=config)
print(result.final_output)