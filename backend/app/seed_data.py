"""
Utility script to populate the SQLite database with sample data
for the PHQuest Philippines quiz game.

It seeds:
- Philippines quiz questions (geography, history, culture)
- A few demo players with password hashes
- Some example game sessions and aggregate stats

Run this from the backend directory (with the venv activated):

    python -m app.seed_data
"""

from sqlalchemy.orm import Session

from .database import SessionLocal, engine, Base
from . import models
from .auth import get_password_hash
from .seed_philippines_questions import seed_philippines_questions


def seed_players(db: Session) -> None:
  """
  Create a few demo players with pre-filled stats for testing.
  Password for all demo players is: 'password123'
  """
  if db.query(models.Player).first():
      # Players already exist, don't duplicate
      return

  demo_password = get_password_hash("password123")

  players = [
      models.Player(
          username="cleopatra",
          email="cleo@example.com",
          password_hash=demo_password,
          total_games=5,
          total_correct_answers=42,
          total_questions_answered=60,
          high_score=420,
      ),
      models.Player(
          username="napoleon",
          email="napoleon@example.com",
          password_hash=demo_password,
          total_games=3,
          total_correct_answers=25,
          total_questions_answered=40,
          high_score=300,
      ),
      models.Player(
          username="mabini",
          email="mabini@example.com",
          password_hash=demo_password,
          total_games=2,
          total_correct_answers=18,
          total_questions_answered=25,
          high_score=220,
      ),
  ]

  db.add_all(players)
  db.commit()


def seed_game_sessions(db: Session) -> None:
  """
  Seed a couple of GameSession rows for the demo players so
  leaderboard and stats have meaningful data.
  """
  if db.query(models.GameSession).first():
      return

  players = db.query(models.Player).all()
  if not players:
      return

  sessions = []
  for p in players:
      sessions.append(
          models.GameSession(
              player_id=p.id,
              session_code=f"PRIV-{p.id}-geography",
              category="geography",
              score=min(p.high_score, 300),
              questions_answered=p.total_questions_answered // 2,
              correct_answers=p.total_correct_answers // 2,
          )
      )

  db.add_all(sessions)
  db.commit()


def main() -> None:
  # Ensure tables exist
  Base.metadata.create_all(bind=engine)

  db = SessionLocal()
  try:
      seed_philippines_questions(db)
      seed_players(db)
      seed_game_sessions(db)
  finally:
      db.close()


if __name__ == "__main__":
  main()


