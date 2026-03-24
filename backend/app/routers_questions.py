from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from . import models, schemas
from .auth import get_current_player
from .database import get_db

router = APIRouter(prefix="/questions", tags=["questions"])


@router.get("/{category}", response_model=schemas.QuestionCategoryResponse)
def get_questions_by_category(
    category: str,
    difficulty: Optional[str] = Query(
        None,
        description=(
            "Difficulty level: easy, medium, or hard. "
            "If omitted, any difficulty is returned. "
            "If no questions exist for the requested difficulty, "
            "the API will gracefully fall back to any difficulty."
        ),
    ),
    limit: int = Query(
        10,
        ge=1,
        le=50,
        description="Maximum number of questions to return.",
    ),
    db: Session = Depends(get_db),
    _player=Depends(get_current_player),  # Require auth but ignore result
):
    """
    Fetch up to `limit` questions for a given category and optional difficulty.
    """
    # Normalize inputs to keep comparisons consistent
    normalized_category = category.lower()
    normalized_difficulty = difficulty.lower() if difficulty else None

    base_query = db.query(models.Question).filter(
        models.Question.category == normalized_category
    )

    # First, try to respect the requested difficulty (if provided)
    if normalized_difficulty:
        difficulty_query = base_query.filter(
            models.Question.difficulty == normalized_difficulty
        )
        difficulty_questions: List[models.Question] = difficulty_query.all()
        
        # Combine: prioritize requested difficulty, then fill with others
        # Use a set to track IDs we've already included
        question_ids = set()
        questions: List[models.Question] = []
        
        # First, add questions of the requested difficulty
        for q in difficulty_questions:
            if len(questions) >= limit:
                break
            questions.append(q)
            question_ids.add(q.id)
        
        # Then fill the rest with any difficulty questions (excluding ones we already have)
        if len(questions) < limit:
            # Fetch all remaining questions from the category to ensure we get enough
            # Filter out duplicates in Python since SQLite doesn't support NOT IN with lists easily
            all_category_questions = base_query.all()
            for q in all_category_questions:
                if len(questions) >= limit:
                    break
                if q.id not in question_ids:
                    questions.append(q)
                    question_ids.add(q.id)
    else:
        # No difficulty provided; return any questions for this category
        questions = base_query.limit(limit).all()

    if not questions:
        raise HTTPException(status_code=404, detail="No questions found for this category")
    return schemas.QuestionCategoryResponse(category=normalized_category, questions=questions)


