from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from app.routes import chat_routes, auth_routes, admin_routes
from app import models

from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles


fastapi_app = FastAPI(title="AI Customer Support Chatbot")

fastapi_app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


fastapi_app.include_router(admin_routes.router)
fastapi_app.include_router(chat_routes.router)
fastapi_app.include_router(auth_routes.router)

fastapi_app.mount(
    "/frontend",
    StaticFiles(directory="frontend", html=True),
    name="frontend"
)


@fastapi_app.get("/")
def root():
    return {"status": "Chatbot Running"}

app = fastapi_app