from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# from database.database import Base, engine
from app.database.database import Base, engine

from app.routes.hcp_routes import router as hcp_router
from app.routes.interaction_routes import router as interaction_router
from app.routes.ai_routes import router as ai_router


app = FastAPI(title="AI First CRM")


Base.metadata.create_all(bind=engine)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(hcp_router)
app.include_router(interaction_router)
app.include_router(ai_router)


@app.get("/")
def home():
    return {
        "message": "AI First CRM API Running"
    }