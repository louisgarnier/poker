"""
Authentication routes: register, login, logout.
"""

from datetime import timedelta
from fastapi import APIRouter, HTTPException, status, Depends

from ..models import UserCreate, UserLogin, UserResponse, Token, UserUpdate
from ..auth import (
    get_password_hash,
    verify_password,
    create_access_token,
    get_current_user_id,
    generate_id,
    ACCESS_TOKEN_EXPIRE_MINUTES,
)
from ...database.connection import get_db_connection

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate):
    """Register a new user."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Check if email already exists
    cursor.execute("SELECT id FROM users WHERE email = ?", (user_data.email,))
    if cursor.fetchone():
        conn.close()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Check if username already exists
    cursor.execute("SELECT id FROM users WHERE username = ?", (user_data.username,))
    if cursor.fetchone():
        conn.close()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )
    
    # Create user
    user_id = generate_id()
    password_hash = get_password_hash(user_data.password)
    
    cursor.execute(
        """
        INSERT INTO users (id, email, username, password_hash, chips_balance)
        VALUES (?, ?, ?, ?, ?)
        """,
        (user_id, user_data.email, user_data.username, password_hash, 10000)
    )
    
    # Create user stats
    stats_id = generate_id()
    cursor.execute(
        """
        INSERT INTO user_stats (id, user_id)
        VALUES (?, ?)
        """,
        (stats_id, user_id)
    )
    
    conn.commit()
    conn.close()
    
    # Create access token
    access_token = create_access_token(
        data={"sub": user_id},
        expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    
    return Token(access_token=access_token)


@router.post("/login", response_model=Token)
async def login(user_data: UserLogin):
    """Login and get access token."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Find user by email
    cursor.execute(
        "SELECT id, password_hash FROM users WHERE email = ?",
        (user_data.email,)
    )
    row = cursor.fetchone()
    conn.close()
    
    if not row:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    user_id, password_hash = row["id"], row["password_hash"]
    
    # Verify password
    if not verify_password(user_data.password, password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    # Create access token
    access_token = create_access_token(
        data={"sub": user_id},
        expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    
    return Token(access_token=access_token)


@router.get("/me", response_model=UserResponse)
async def get_current_user(user_id: str = Depends(get_current_user_id)):
    """Get current user profile."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        """
        SELECT id, email, username, avatar_url, chips_balance, created_at
        FROM users WHERE id = ?
        """,
        (user_id,)
    )
    row = cursor.fetchone()
    conn.close()
    
    if not row:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return UserResponse(
        id=row["id"],
        email=row["email"],
        username=row["username"],
        avatar_url=row["avatar_url"],
        chips_balance=row["chips_balance"],
        created_at=row["created_at"]
    )


@router.patch("/me", response_model=UserResponse)
async def update_current_user(
    update_data: UserUpdate,
    user_id: str = Depends(get_current_user_id)
):
    """Update current user profile."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Check if username is taken (if updating)
    if update_data.username:
        cursor.execute(
            "SELECT id FROM users WHERE username = ? AND id != ?",
            (update_data.username, user_id)
        )
        if cursor.fetchone():
            conn.close()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already taken"
            )
    
    # Build update query
    updates = []
    values = []
    if update_data.username is not None:
        updates.append("username = ?")
        values.append(update_data.username)
    if update_data.avatar_url is not None:
        updates.append("avatar_url = ?")
        values.append(update_data.avatar_url)
    
    if updates:
        updates.append("updated_at = CURRENT_TIMESTAMP")
        values.append(user_id)
        cursor.execute(
            f"UPDATE users SET {', '.join(updates)} WHERE id = ?",
            values
        )
        conn.commit()
    
    # Fetch updated user
    cursor.execute(
        """
        SELECT id, email, username, avatar_url, chips_balance, created_at
        FROM users WHERE id = ?
        """,
        (user_id,)
    )
    row = cursor.fetchone()
    conn.close()
    
    return UserResponse(
        id=row["id"],
        email=row["email"],
        username=row["username"],
        avatar_url=row["avatar_url"],
        chips_balance=row["chips_balance"],
        created_at=row["created_at"]
    )
