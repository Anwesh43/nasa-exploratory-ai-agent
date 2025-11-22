from pydantic_ai import Agent
from tools.nasa_tools import getAsteroidDetails, getAsteroidsNearToEarth
import sys
from dotenv import load_dotenv

load_dotenv()

agent = Agent(model="openai:gpt-4o", system_prompt="You are an helpful ai agent which will help with nasa analytics data. For now you can use tools to get asteroids that are approaching to earth",
              tools=[getAsteroidsNearToEarth, getAsteroidDetails])


def run_sync(prompt: str):
    result = agent.run_sync(prompt)
    return result.output


if __name__ == "__main__" and len(sys.argv) >= 2:
    prompt = " ".join(sys.argv[1:])
    print(f"User:{prompt}")
    print(f"AI: {run_sync(prompt=prompt)}")
