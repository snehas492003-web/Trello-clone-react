from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.card import CardCreate, CardRead, CardUpdate
from app.services import card_service

router = APIRouter(
    prefix="/boards/{board_id}/lists/{list_id}/cards",
    tags=["cards"],
)


@router.post("", response_model=CardRead, status_code=status.HTTP_201_CREATED)
async def create_card(
    board_id: int,
    list_id: int,
    body: CardCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> CardRead:
    row = await card_service.create_card(db, board_id, list_id, current_user.id, body)
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="List not found")
    return row


@router.get("", response_model=list[CardRead])
async def list_cards(
    board_id: int,
    list_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> list[CardRead]:
    rows = await card_service.list_cards(db, board_id, list_id, current_user.id)
    if rows is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="List not found")
    return rows


@router.get("/{card_id}", response_model=CardRead)
async def get_card(
    board_id: int,
    list_id: int,
    card_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> CardRead:
    row = await card_service.get_card(db, board_id, list_id, card_id, current_user.id)
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Card not found")
    return row


@router.patch("/{card_id}", response_model=CardRead)
async def update_card(
    board_id: int,
    list_id: int,
    card_id: int,
    body: CardUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> CardRead:
    row = await card_service.update_card(
        db, board_id, list_id, card_id, current_user.id, body
    )
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Card not found")
    return row


@router.delete("/{card_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_card(
    board_id: int,
    list_id: int,
    card_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> None:
    ok = await card_service.delete_card(
        db, board_id, list_id, card_id, current_user.id
    )
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Card not found")