from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from database import Base
from database import engine

from routes.history import router as history_router
from routes.dashboard import router as dashboard_router
from routes.movies import router as movies_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(history_router)
app.include_router(dashboard_router)
app.include_router(movies_router)

@app.exception_handler(
    RequestValidationError
)
async def validation_handler(
    request,
    exc
):
    return JSONResponse(
        status_code=400,
        content={
            "success": False,
            "message": "Invalid request"
        }
    )