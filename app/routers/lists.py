from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.list import ListCreate, ListRead, ListUpdate
from app.services import list_service

router = APIRouter(prefix="/boards/{board_id}/lists", tags=["lists"])


@router.post("", response_model=ListRead, status_code=status.HTTP_201_CREATED)
async def create_list(
    board_id: int,
    body: ListCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> ListRead:
    row = await list_service.create_list(db, board_id, current_user.id, body)
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Board not found")
    return row


@router.get("", response_model=list[ListRead])
async def list_lists(
    board_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> list[ListRead]:
    rows = await list_service.list_lists(db, board_id, current_user.id)
    if rows is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Board not found")
    return rows


@router.get("/{list_id}", response_model=ListRead)
async def get_list(
    board_id: int,
    list_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> ListRead:
    row = await list_service.get_list(db, board_id, list_id, current_user.id)
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="List not found")
    return row


@router.patch("/{list_id}", response_model=ListRead)
async def update_list(
    board_id: int,
    list_id: int,
    body: ListUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> ListRead:
    row = await list_service.update_list(db, board_id, list_id, current_user.id, body)
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="List not found")
    return row


@router.delete("/{list_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_list(
    board_id: int,
    list_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> None:
    ok = await list_service.delete_list(db, board_id, list_id, current_user.id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="List not found")