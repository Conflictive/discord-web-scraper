"""Pydantic schemas for subscriptions.

Defines response and request data validation models for the API.
"""

from pydantic import BaseModel, Field

from src.schemas.base import ORMResponseModel


class SubscriptionResponse(ORMResponseModel):
    """API response model representing skin details."""

    id: int = Field(gt=0, description="Unique identifier for the subscription")
    user_id: int = Field(gt=0, description="Unique identifier for the user")
    skin_id: int = Field(gt=0, description="Unique identifier for the skin")


class SubscriptionCreate(BaseModel):
    """Request data for creating a user's skin subscription."""

    user_id: int = Field(gt=0, description="Discord ID of the subscribing user.")
    skin_id: int = Field(gt=0, description="Unique ID of the skin.")
