from fastapi import FastAPI
from app.routes import router
from app.config import settings

app = FastAPI(title="Axiom Service AI", version="0.1.0")

app.include_router(router)

@app.get("/")
async def root():
    return {"message": "Welcome to Axiom Service AI", "env": settings.app_env}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
