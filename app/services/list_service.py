from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.board_list import BoardList
from app.schemas.list import ListCreate, ListUpdate
from app.services import board_service


async def list_lists(
    db: AsyncSession, board_id: int, owner_id: int
) -> list[BoardList] | None:
    if await board_service.get_board(db, board_id, owner_id) is None:
        return None
    result = await db.execute(
        select(BoardList)
        .where(BoardList.board_id == board_id)
        .order_by(BoardList.position.asc(), BoardList.id.asc())
    )
    return list(result.scalars().all())


async def get_list(
    db: AsyncSession, board_id: int, list_id: int, owner_id: int
) -> BoardList | None:
    if await board_service.get_board(db, board_id, owner_id) is None:
        return None
    result = await db.execute(
        select(BoardList).where(
            BoardList.id == list_id,
            BoardList.board_id == board_id,
        )
    )
    return result.scalar_one_or_none()


async def create_list(
    db: AsyncSession, board_id: int, owner_id: int, data: ListCreate
) -> BoardList | None:
    if await board_service.get_board(db, board_id, owner_id) is None:
        return None
    row = BoardList(
        board_id=board_id,
        title=data.title.strip(),
        position=data.position,
    )
    db.add(row)
    await db.commit()
    await db.refresh(row)
    return row


async def update_list(
    db: AsyncSession,
    board_id: int,
    list_id: int,
    owner_id: int,
    data: ListUpdate,
) -> BoardList | None:
    row = await get_list(db, board_id, list_id, owner_id)
    if row is None:
        return None
    if data.title is not None:
        row.title = data.title.strip()
    if data.position is not None:
        row.position = data.position
    await db.commit()
    await db.refresh(row)
    return row


async def delete_list(
    db: AsyncSession, board_id: int, list_id: int, owner_id: int
) -> bool:
    row = await get_list(db, board_id, list_id, owner_id)
    if row is None:
        return False
    await db.delete(row)
    await db.commit()
    return True