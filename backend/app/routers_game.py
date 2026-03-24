import random
import string
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from . import auth, models, schemas
from .database import get_db

router = APIRouter(prefix="/game", tags=["game"])


def _generate_session_code(length: int = 6) -> str:
    """
    Generate a simple alphanumeric session code.
    """
    chars = string.ascii_uppercase + string.digits
    return "".join(random.choice(chars) for _ in range(length))


def _get_or_create_session(
    db: Session, player: models.Player, category: str, session_code: Optional[str]
) -> models.GameSession:
    """
    Ensure a game session exists for this player, category, and session code.
    When session_code is None, create a private session for this player.
    """
    if not session_code:
        # Private session identified by player and category with no shared code
        session_code = f"PRIV-{player.id}-{category}"

    session = (
        db.query(models.GameSession)
        .filter(
            models.GameSession.player_id == player.id,
            models.GameSession.category == category,
            models.GameSession.session_code == session_code,
        )
        .first()
    )
    if session:
        return session

    new_session = models.GameSession(
        player_id=player.id,
        category=category,
        session_code=session_code,
    )
    db.add(new_session)
    db.commit()
    db.refresh(new_session)
    return new_session


@router.post("/submit-answer", response_model=schemas.SubmitAnswerResponse)
def submit_answer(
    payload: schemas.SubmitAnswerRequest,
    db: Session = Depends(get_db),
    current_player: models.Player = Depends(auth.get_current_player),
):
    """
    Submit an answer for a question and update the player's score and stats.
    """
    question = db.query(models.Question).filter(models.Question.id == payload.question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    # Use question category for the session
    session = _get_or_create_session(
        db=db,
        player=current_player,
        category=question.category,
        session_code=payload.session_code,
    )

    is_correct = payload.selected_option.upper() == question.correct_option

    # Simple scoring logic: +10 points per correct answer
    session.questions_answered += 1
    current_player.total_questions_answered += 1

    if is_correct:
        session.correct_answers += 1
        session.score += 10
        current_player.total_correct_answers += 1

    # Update aggregate stats and high score
    current_player.total_games = max(current_player.total_games, 1)
    if session.score > current_player.high_score:
        current_player.high_score = session.score

    db.add(session)
    db.add(current_player)
    db.commit()
    db.refresh(session)
    db.refresh(current_player)

    return schemas.SubmitAnswerResponse(
        correct=is_correct,
        correct_option=question.correct_option,
        new_score=session.score,
        questions_answered=session.questions_answered,
        correct_answers=session.correct_answers,
    )


@router.post("/submit-answers-bulk", response_model=schemas.SubmitAnswerResponse)
def submit_answers_bulk(
    payload: schemas.SubmitAnswersBulkRequest,
    db: Session = Depends(get_db),
    current_player: models.Player = Depends(auth.get_current_player),
):
    """
    Submit a list of answers and update the player's score and stats once.
    """
    last_correct = False
    last_correct_option = ""
    
    # Track sessions modified to commit once (though we use db.commit() at end)
    # But we need to ensure sessions are updated correctly in each iteration
    
    for item in payload.answers:
        question = db.query(models.Question).filter(models.Question.id == item.question_id).first()
        if not question:
            continue

        session = _get_or_create_session(
            db=db,
            player=current_player,
            category=question.category,
            session_code=payload.session_code,
        )

        is_correct = item.selected_option.upper() == question.correct_option
        last_correct = is_correct
        last_correct_option = question.correct_option

        session.questions_answered += 1
        current_player.total_questions_answered += 1

        if is_correct:
            session.correct_answers += 1
            session.score += 10
            current_player.total_correct_answers += 1

        if session.score > current_player.high_score:
            current_player.high_score = session.score

        db.add(session)

    current_player.total_games = max(current_player.total_games, 1)
    db.add(current_player)
    db.commit()
    
    # Return status of the last answer submitted in the bulk set
    # Or we could return a total summary, but let's keep it simple for now
    # We'll fetch one representative session to return correct current stats
    last_session = db.query(models.GameSession).filter(
        models.GameSession.player_id == current_player.id
    ).order_by(models.GameSession.id.desc()).first()

    return schemas.SubmitAnswerResponse(
        correct=last_correct,
        correct_option=last_correct_option,
        new_score=last_session.score if last_session else 0,
        questions_answered=last_session.questions_answered if last_session else 0,
        correct_answers=last_session.correct_answers if last_session else 0,
    )


