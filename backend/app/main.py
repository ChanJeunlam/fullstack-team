from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth_router, equipment_router, bookings_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Laboratory Management System", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(equipment_router)
app.include_router(bookings_router)

@app.get("/")
def root():
    return {"message": "Laboratory Management System API", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
