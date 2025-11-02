from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine
from . import models
from .routers import auth_router, sweets_router

# ✅ Create only ONE FastAPI app instance
app = FastAPI(title="Sweet Shop Management API")

# ✅ Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # you can replace * with ["http://localhost:5173"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Create database tables (if not already created)
models.Base.metadata.create_all(bind=engine)

# ✅ Register routers
app.include_router(auth_router.router)
app.include_router(sweets_router.router)
