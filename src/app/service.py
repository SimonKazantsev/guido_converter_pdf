import asyncio
from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.containers import ApplicationContainer

@asynccontextmanager
async def lifespan(app: FastAPI):
    container = ApplicationContainer()
    container.init_resources()
    consumer = await container.kafka_client()
    asyncio.create_task(consumer.process_queue())
    yield
    container.shutdown_resources()

app = FastAPI(lifespan=lifespan)
