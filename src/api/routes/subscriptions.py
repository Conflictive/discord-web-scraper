"""Subscription API route handlers.

Provides REST endpoints for fetching and managing skins.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.database.repositories.skin_repo import get_skin
from src.database.repositories.subscription_repo import (
    create_subscription as sub_create,
)
from src.database.session import get_db
from src.schemas.subscription import SubscriptionCreate, SubscriptionResponse

router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])


@router.post(
    "/",
    response_model=SubscriptionResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Creates a subscription",
)
async def create_subscription(
    data: SubscriptionCreate, db: AsyncSession = Depends(get_db)
):
    """Creates a subscription from the user_id and skin_id."""
    skin = await get_skin(db, data.skin_id)

    if not skin:
        raise HTTPException(
            status=status.HTTP_404_NOT_FOUND,
            detail="Skin was not found",
        )

    result = await sub_create(db, data.user_id, data.skin_id)

    return result
