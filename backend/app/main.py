from fastapi import FastAPI
from app.database import Base, engine
from app import models
from app.api import images  # your router file
from fastapi.middleware.cors import CORSMiddleware
from app.api import plots

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Carbon MVR Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React app
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(images.router)
app.include_router(plots.router)
@app.get("/")
def health():
    return {"status": "Carbon MVR Backend is running"}

