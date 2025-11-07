"""Main entry point for the User Management API using FastAPI.

This module sets up the FastAPI application, connects the routers, and creates the
SQLite database on startup.
"""

from fastapi import FastAPI
from routers import health, user
from database import Base, engine

app = FastAPI(title="User Management API")

# Create database tables when the application starts.
# In a real‑world scenario you might use Alembic migrations, but for the
# purposes of this exercise creating the tables automatically keeps the
# code lightweight.
Base.metadata.create_all(bind=engine)

# Include the routers.
app.include_router(health.router)
app.include_router(user.router, prefix="/users", tags=["users"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

