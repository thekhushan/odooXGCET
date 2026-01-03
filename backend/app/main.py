from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.auth import router as auth_router
from app.routes.employee import router as employee_router
from app.routes.attendance import router as attendance_router
from app.routes.leave import router as leave_router
from app.routes.payroll import router as payroll_router




app = FastAPI(
    title="Dayflow HRMS API",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8080",
        "http://127.0.0.1:8080",
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/")
def root():
    return {"message": "Dayflow HRMS backend is running"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


# Register routers
app.include_router(auth_router)
app.include_router(employee_router)
app.include_router(attendance_router)
app.include_router(leave_router)
app.include_router(payroll_router)

