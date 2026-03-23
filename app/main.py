from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routes import auth, users, profiles, records, files

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="HealthLink API",
    description="Digital Health Platform Backend",
    version="1.0.0"
)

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
