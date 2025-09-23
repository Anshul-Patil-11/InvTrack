from fastapi import FastAPI
from app.routers import products, users
from app.database import Base, engine

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="InvTrack API")

# Include routers
app.include_router(products.router)
app.include_router(users.router)  