from agents.kr_agent import communicateWhoAgent
import sys 
import asyncio 

if __name__ == "__main__" and len(sys.argv) > 1:
    asyncio.run(communicateWhoAgent(" ".join(sys.argv[1:])))