from fastapi import FastAPI
from database import engine
import models
from routers.users import users

app = FastAPI()

@app.get("/healthy")
async def root():
    return {"status": True}


models.Base.metadata.create_all(bind=engine)

app.include_router(users.router)



