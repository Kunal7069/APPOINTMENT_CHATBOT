from fastapi import FastAPI
from api import chat, reset

app = FastAPI(title="Appointment Booking Agent's API")

# Include routers
app.include_router(chat.router)
app.include_router(reset.router)

