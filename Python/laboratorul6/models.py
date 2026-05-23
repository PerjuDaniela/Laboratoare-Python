from pydantic import BaseModel, Field
from typing import Optional


# Model pentru sarcină
class Task(BaseModel):

    title: str = Field(..., min_length=1, max_length=100)

    description: Optional[str] = None

    priority: str = Field(
        default="medium",
        pattern="^(low|medium|high)$"
    )

    completed: bool = False


# Model pentru răspuns
class TaskResponse(Task):

    id: int

    created_at: str