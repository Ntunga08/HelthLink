from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import init_db
from app.routes import auth, users, profiles, records, files
from app.config import settings

app = FastAPI(
    title="HealthLink API",
    description="Digital Health Platform Backend with Supabase",
    version="1.0.0"
)

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    init_db()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(profiles.router)
app.include_router(records.router)
app.include_router(files.router)

@app.get("/")
def root():
    return {"message": "HealthLink API is running", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
