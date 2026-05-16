from pydantic_ai import Agent 
from tools.who_kr_tool import getWhoasByCharacters, getWhoasInMovies, getWhoasInYears, getWhoasUnderDirectors, combineVideosWithAudio
from prompts.kr_whoa_prompt import SYSTEM_PROMPT
from dotenv import load_dotenv

load_dotenv()

agent = Agent(
    model = "openai:gpt-5.5",
    tools = [getWhoasByCharacters, getWhoasInMovies, getWhoasInYears, getWhoasUnderDirectors, combineVideosWithAudio],
    system_prompt = SYSTEM_PROMPT
)

async def communicateWhoAgent(prompt : str):
    async with agent.run_stream(prompt) as result:
        async for token in result.stream_text(delta=True):
            print(token, end = "")
            #yield token 