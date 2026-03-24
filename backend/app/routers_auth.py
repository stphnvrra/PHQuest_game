from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from . import auth, models, schemas
from .database import get_db

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=schemas.PlayerPublic, status_code=status.HTTP_201_CREATED)
def register_player(payload: schemas.PlayerCreate, db: Session = Depends(get_db)):
    """
    Register a new player.
    """
    # Ensure unique username and email
    if db.query(models.Player).filter(models.Player.username == payload.username).first():
        raise HTTPException(status_code=400, detail="Username already taken")
    if db.query(models.Player).filter(models.Player.email == payload.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    player = models.Player(
        username=payload.username,
        email=payload.email,
        password_hash=auth.get_password_hash(payload.password),
    )
    db.add(player)
    db.commit()
    db.refresh(player)
    return player


@router.post("/login", response_model=schemas.Token)
def login_player(payload: schemas.PlayerLogin, db: Session = Depends(get_db)):
    """
    Authenticate player and return a JWT access token.
    """
    player = auth.authenticate_player(db, payload.username, payload.password)
    if not player:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = auth.create_access_token({"sub": player.username})
    return schemas.Token(access_token=token)


