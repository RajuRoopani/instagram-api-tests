"""
Shared Pydantic models and in-memory storage for the Instagram-like app.
All routers import storage dicts from here to ensure shared state.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional
from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# In-memory storage (shared across all routers)
# ---------------------------------------------------------------------------

users_db: dict = {}        # user_id  -> user dict
posts_db: dict = {}        # post_id  -> post dict
followers_db: dict = {}    # user_id  -> set of follower user_ids
following_db: dict = {}    # user_id  -> set of followed user_ids
likes_db: dict = {}        # post_id  -> set of user_ids
comments_db: dict = {}     # post_id  -> list of comment dicts
messages_db: list = []     # list of message dicts
group_chats_db: dict = {}  # chat_id  -> group chat dict


# ---------------------------------------------------------------------------
# User models
# ---------------------------------------------------------------------------

class UserCreate(BaseModel):
    username: str
    display_name: str
    bio: Optional[str] = ""
    profile_picture_url: Optional[str] = ""


class UserUpdate(BaseModel):
    username: Optional[str] = None
    display_name: Optional[str] = None
    bio: Optional[str] = None
    profile_picture_url: Optional[str] = None


class UserResponse(BaseModel):
    id: str
    username: str
    display_name: str
    bio: str
    profile_picture_url: str
    created_at: datetime
    follower_count: int = 0
    following_count: int = 0


# ---------------------------------------------------------------------------
# Post models
# ---------------------------------------------------------------------------

class PostCreate(BaseModel):
    user_id: str
    content_type: str = Field(..., description="One of: photo, status, video")
    content_url: Optional[str] = ""
    caption: Optional[str] = ""


class PostUpdate(BaseModel):
    caption: Optional[str] = None
    content_url: Optional[str] = None


class PostResponse(BaseModel):
    id: str
    user_id: str
    content_type: str
    content_url: str
    caption: str
    created_at: datetime
    original_post_id: Optional[str] = None
    repost_count: int = 0
    like_count: int = 0


# ---------------------------------------------------------------------------
# Follow models
# ---------------------------------------------------------------------------

class FollowRequest(BaseModel):
    follower_id: str


class UnfollowRequest(BaseModel):
    follower_id: str


# ---------------------------------------------------------------------------
# Like models
# ---------------------------------------------------------------------------

class LikeRequest(BaseModel):
    user_id: str


# ---------------------------------------------------------------------------
# Comment models
# ---------------------------------------------------------------------------

class CommentCreate(BaseModel):
    user_id: str
    text: str


class CommentResponse(BaseModel):
    id: str
    post_id: str
    user_id: str
    text: str
    created_at: datetime


# ---------------------------------------------------------------------------
# Helper factories
# ---------------------------------------------------------------------------

def make_user(user_id: str, data: UserCreate) -> dict:
    """Build a user dict from a UserCreate payload."""
    return {
        "id": user_id,
        "username": data.username,
        "display_name": data.display_name,
        "bio": data.bio or "",
        "profile_picture_url": data.profile_picture_url or "",
        "created_at": datetime.now(tz=timezone.utc).isoformat(),
    }


def make_post(post_id: str, data: PostCreate) -> dict:
    """Build a post dict from a PostCreate payload."""
    return {
        "id": post_id,
        "user_id": data.user_id,
        "content_type": data.content_type,
        "content_url": data.content_url or "",
        "caption": data.caption or "",
        "created_at": datetime.now(tz=timezone.utc).isoformat(),
        "original_post_id": None,
        "repost_count": 0,
        "like_count": 0,
    }


def make_comment(comment_id: str, post_id: str, data: CommentCreate) -> dict:
    """Build a comment dict from a CommentCreate payload."""
    return {
        "id": comment_id,
        "post_id": post_id,
        "user_id": data.user_id,
        "text": data.text,
        "created_at": datetime.now(tz=timezone.utc).isoformat(),
    }
