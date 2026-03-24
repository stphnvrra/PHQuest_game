from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from . import models, schemas
from .auth import get_current_player
from .database import get_db

router = APIRouter(prefix="/leaderboard", tags=["leaderboard"])


@router.get("", response_model=schemas.LeaderboardResponse)
def get_leaderboard(
    db: Session = Depends(get_db),
    _player=Depends(get_current_player),  # Require auth to view leaderboard
):
    """
    Get top players sorted by high score.
    """
    players = (
        db.query(models.Player)
        .filter(models.Player.high_score > 0)
        .order_by(models.Player.high_score.desc())
        .limit(50)
        .all()
    )
    entries = [
        schemas.LeaderboardEntry(
            player_id=p.id,
            username=p.username,
            high_score=p.high_score,
        )
        for p in players
    ]
    return schemas.LeaderboardResponse(entries=entries)


