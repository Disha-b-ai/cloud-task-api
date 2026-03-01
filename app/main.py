from fastapi import FastAPI
from app.db.database import engine, Base
from app.api.routes import auth
from app.api.deps import get_current_user
from fastapi import Depends
from app.api.routes import projects
from app.api.routes import tasks

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(projects.router)
app.include_router(tasks.router)

@app.get("/")
def home():
    return {"message": "Cloud Task API Running 🚀"}
@app.get("/protected")
def protected_route(current_user=Depends(get_current_user)):
    return {"message": f"Hello {current_user.email}, you are authorized 🔐"}
