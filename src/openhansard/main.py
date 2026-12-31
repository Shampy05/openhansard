from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from openhansard.config import settings
from openhansard.store import Conn, create_pool


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    async with create_pool(settings.database_url) as pool:
        await pool.wait()
        app.state.pool = pool
        yield


app = FastAPI(title="OpenHansard", lifespan=lifespan)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/health/db")
async def health_db(conn: Conn) -> dict[str, str]:
    await conn.execute("SELECT 1")
    return {"database": "ok"}
