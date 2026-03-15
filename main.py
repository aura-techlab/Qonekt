from fastapi import FastAPI

from app.presentation.auth_routes import router as auth_router
from app.presentation.discover_routes import router as discover_router
from app.presentation.profile_routes import router as profile_router
from app.presentation.request_routes import router as request_router

app = FastAPI(
    title="IRL Link App API",
    description="Community meetup platform without chat",
    version="1.0.0",
)


@app.get("/")
async def root():
    return {"message": "IRL Link backend running"}


app.include_router(auth_router)
app.include_router(profile_router)
app.include_router(discover_router)
app.include_router(request_router)