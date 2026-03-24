from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from . import auth, models, schemas
from .database import get_db

router = APIRouter(prefix="/player", tags=["player"])


@router.get("/me", response_model=schemas.PlayerPublic)
def get_current_player_info(
    current_player: models.Player = Depends(auth.get_current_player),
):
    """
    Get current authenticated player's public info.
    """
    return current_player


@router.get("/me/stats", response_model=schemas.PlayerStats)
def get_current_player_stats(
    current_player: models.Player = Depends(auth.get_current_player),
):
    """
    Get aggregate statistics for the current authenticated player.
    """
    return auth.to_player_stats_model(current_player)


@router.get("/stats/{player_id}", response_model=schemas.PlayerStats)
def get_player_stats(
    player_id: int,
    db: Session = Depends(get_db),
    _current=Depends(auth.get_current_player),
):
    """
    Get aggregate statistics for a player by ID.
    """
    player = db.query(models.Player).filter(models.Player.id == player_id).first()
    if not player:
        raise HTTPException(status_code=404, detail="Player not found")
    return auth.to_player_stats_model(player)


