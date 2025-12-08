from fastapi import FastAPI
from contextlib import asynccontextmanager
from schemas import GeoData
from services.query import nlocate_stations, clocate_stations
from services.data_loader import load_data
import asyncio


async def refresh_data_loop():
    while True:
        await asyncio.sleep(24 * 3600)
        load_data()
        print("Data refreshed")


@asynccontextmanager
async def lifespan(app):
    # Startup
    load_data()
    print("Initial data loaded")

    # Start background refresh task
    task = asyncio.create_task(refresh_data_loop())

    yield

    # Shutdown
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass


app = FastAPI(lifespan=lifespan)


@app.post("/nlocate")
def nlocate(rdata: GeoData):
    return nlocate_stations(rdata)

@app.post("/clocate")
def clocate(rdata: GeoData):
    return clocate_stations(rdata)