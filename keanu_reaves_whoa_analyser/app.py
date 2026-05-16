from agents.kr_agent import analysePrompt
import sys 
import asyncio 

if __name__ == "__main__" and len(sys.argv) > 1:
    asyncio.run(analysePrompt(" ".join(sys.argv[1:])))