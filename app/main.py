from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.upload import router as upload_router
from app.routes.compare import router as compare_router
from app.routes.risk import router as risk_router

app = FastAPI()

# Cors
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# routes
app.include_router(upload_router)
app.include_router(compare_router)
app.include_router(risk_router)


@app.get("/")
def home():
    return {
        "message": "Legal AI Backend Running"
    }