from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware

from . import models
from .database import Base, SessionLocal, engine, get_db
from .routers_auth import router as auth_router
from .routers_game import router as game_router
from .routers_leaderboard import router as leaderboard_router
from .routers_players import router as players_router
from .routers_questions import router as questions_router
from .seed_questions import seed_world_history_questions

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Chronoquest API")

# Allow Expo Go / React Native dev servers to call the API easily
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health_check(db=Depends(get_db)):
    """
    Simple health check and one-time seeding of example questions.
    """
    seed_world_history_questions(db)
    return {"status": "ok", "message": "Chronoquest API"}


# Register routers
app.include_router(auth_router)
app.include_router(questions_router)
app.include_router(game_router)
app.include_router(leaderboard_router)
app.include_router(players_router)


