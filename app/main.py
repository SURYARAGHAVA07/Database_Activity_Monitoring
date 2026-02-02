from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.logs import router as logs_router
from app.routes.stats import router as stats_router

app = FastAPI(
    title="Database Activity Monitoring System",
    version="1.0"
)

# 🔥 ADD THIS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow frontend access
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(logs_router)
app.include_router(stats_router)

@app.get("/")
def root():
    return {"status": "DAM Backend Running"}