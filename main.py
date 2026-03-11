from fastapi import FastAPI
from .routes import router,ask_router
app=FastAPI()
app.include_router(router)
app.include_router(ask_router)
