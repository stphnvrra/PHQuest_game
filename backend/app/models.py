from datetime import datetime

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.orm import relationship

from .database import Base


class Player(Base):
    """
    Basic player account and accumulated statistics.
    """

    __tablename__ = "players"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(120), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)

    # Aggregate stats for leaderboard and player stats screen
    total_games = Column(Integer, default=0, nullable=False)
    total_correct_answers = Column(Integer, default=0, nullable=False)
    total_questions_answered = Column(Integer, default=0, nullable=False)
    high_score = Column(Integer, default=0, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)

    game_sessions = relationship("GameSession", back_populates="player")


class GameSession(Base):
    """
    Represents one quiz battle session for a single player.
    Multiple players can be in the same "room" by sharing a session_code.
    """

    __tablename__ = "game_sessions"

    id = Column(Integer, primary_key=True, index=True)
    player_id = Column(Integer, ForeignKey("players.id"), nullable=False)
    session_code = Column(String(20), index=True, nullable=False)
    category = Column(String(50), nullable=False)

    score = Column(Integer, default=0, nullable=False)
    questions_answered = Column(Integer, default=0, nullable=False)
    correct_answers = Column(Integer, default=0, nullable=False)

    started_at = Column(DateTime, default=datetime.utcnow)
    finished_at = Column(DateTime, nullable=True)

    player = relationship("Player", back_populates="game_sessions")


class Question(Base):
    """
    Trivia questions. Seed this table with world history questions.
    """

    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    category = Column(String(50), index=True, nullable=False)
    # Difficulty levels: "easy", "medium", "hard"
    difficulty = Column(String(10), index=True, nullable=False, default="medium")
    text = Column(String(255), nullable=False)
    option_a = Column(String(255), nullable=False)
    option_b = Column(String(255), nullable=False)
    option_c = Column(String(255), nullable=False)
    option_d = Column(String(255), nullable=False)
    correct_option = Column(String(1), nullable=False)  # 'A', 'B', 'C', or 'D'


