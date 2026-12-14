

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
from models.user import User
from models.employee import Employee
from models.password_reset import PasswordResetToken

from routers.auth_router import router as auth_router
from routers.employee_router import router as employee_router


# Create database tables
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="Employee Management System",
    description="Employee Management System using FastAPI and MySQL",
    version="1.0.0"
)


# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include routers
app.include_router(auth_router)
app.include_router(employee_router)


@app.get("/")
def home():
    return {
        "message": "Employee Management System API is running"
    }
