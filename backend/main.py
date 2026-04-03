from fastapi import FastAPI
from prisma import Prisma
from contextlib import asynccontextmanager

# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     global prisma
#     prisma = Prisma()
#     await prisma.connect()
#     yield
#     await prisma.disconnect()

app = FastAPI(title="AI Swarm API")

@app.get("/")
async def root():
    return {"status": "Swarm Backend Ready", "agents": ["researcher", "analyzer", "synthesizer"]}

@app.get("/health")
async def health():
    return {"status": "healthy"}
