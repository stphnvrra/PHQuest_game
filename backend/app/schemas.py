from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, EmailStr, Field


class PlayerBase(BaseModel):
    username: str = Field(..., max_length=50)
    email: EmailStr


class PlayerCreate(PlayerBase):
    # Accept any user-entered password; FastAPI will still hash it server-side.
    password: str


class PlayerLogin(BaseModel):
    username: str
    password: str


class PlayerPublic(PlayerBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class PlayerStats(BaseModel):
    id: int
    username: str
    total_games: int
    total_correct_answers: int
    total_questions_answered: int
    high_score: int
    accuracy: float

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class QuestionOut(BaseModel):
    id: int
    category: str
    difficulty: str
    text: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str

    class Config:
        from_attributes = True


class QuestionCategoryResponse(BaseModel):
    category: str
    questions: List[QuestionOut]


class SubmitAnswerItem(BaseModel):
    question_id: int
    selected_option: str = Field(..., pattern="^[ABCD]$")


class SubmitAnswerRequest(SubmitAnswerItem):
    # Optional session code so multiple players can battle in the same room
    session_code: Optional[str] = None


class SubmitAnswersBulkRequest(BaseModel):
    answers: List[SubmitAnswerItem]
    # Optional session code so multiple players can battle in the same room
    session_code: Optional[str] = None


class SubmitAnswerResponse(BaseModel):
    correct: bool
    correct_option: str
    new_score: int
    questions_answered: int
    correct_answers: int


class LeaderboardEntry(BaseModel):
    player_id: int
    username: str
    high_score: int

    class Config:
        from_attributes = True


class LeaderboardResponse(BaseModel):
    entries: List[LeaderboardEntry]


