"""
Pydantic models for API requests and responses.

⚠️ Before making changes, read: ../../docs/workflow/BEST_PRACTICES.md
Always check with the user before modifying this file.
"""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


# ============================================
# AUTH MODELS
# ============================================

class UserCreate(BaseModel):
    """Model for user registration."""
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=30)
    password: str = Field(..., min_length=6)


class UserLogin(BaseModel):
    """Model for user login."""
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    """Model for user response (public data)."""
    id: str
    email: EmailStr
    username: str
    avatar_url: Optional[str] = None
    chips_balance: int
    created_at: datetime

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    """Model for updating user profile."""
    username: Optional[str] = Field(None, min_length=3, max_length=30)
    avatar_url: Optional[str] = None


class Token(BaseModel):
    """Model for JWT token response."""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Model for decoded token data."""
    user_id: Optional[str] = None


# ============================================
# USER STATS MODELS
# ============================================

class UserStatsResponse(BaseModel):
    """Model for user statistics."""
    hands_played: int
    hands_won: int
    total_winnings: int
    biggest_pot_won: int
    win_rate: float = 0.0

    class Config:
        from_attributes = True


# ============================================
# TABLE MODELS
# ============================================

class TableCreate(BaseModel):
    """Model for creating a poker table."""
    name: str = Field(..., min_length=3, max_length=50)
    small_blind: int = Field(default=10, ge=1)
    big_blind: int = Field(default=20, ge=2)
    max_players: int = Field(default=9, ge=2, le=9)


class TableResponse(BaseModel):
    """Model for table response."""
    id: str
    name: str
    creator_id: str
    small_blind: int
    big_blind: int
    max_players: int
    current_players: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class TablePlayerResponse(BaseModel):
    """Model for a player at a table."""
    user_id: str
    username: str
    seat_number: int
    chips_at_table: int

    class Config:
        from_attributes = True




