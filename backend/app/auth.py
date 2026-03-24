from datetime import datetime, timedelta
from typing import Optional

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session

from . import models, schemas
from .database import get_db

# In a production app, load these from environment variables
SECRET_KEY = "CHANGE_ME_TO_A_RANDOM_SECRET_KEY"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 hours

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a signed JWT access token.
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def get_player_by_username(db: Session, username: str) -> Optional[models.Player]:
    return db.query(models.Player).filter(models.Player.username == username).first()


def authenticate_player(db: Session, username: str, password: str) -> Optional[models.Player]:
    player = get_player_by_username(db, username)
    if not player:
        return None
    if not verify_password(password, player.password_hash):
        return None
    return player


async def get_current_player(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
) -> models.Player:
    """
    Dependency that returns the currently authenticated player using the JWT token.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    player = get_player_by_username(db, username=username)
    if player is None:
        raise credentials_exception
    return player


def to_player_stats_model(player: models.Player) -> schemas.PlayerStats:
    """
    Convert a Player ORM model into a PlayerStats schema including accuracy calculation.
    """
    total_questions = max(player.total_questions_answered, 1)
    accuracy = player.total_correct_answers / float(total_questions)
    return schemas.PlayerStats(
        id=player.id,
        username=player.username,
        total_games=player.total_games,
        total_correct_answers=player.total_correct_answers,
        total_questions_answered=player.total_questions_answered,
        high_score=player.high_score,
        accuracy=accuracy,
    )


