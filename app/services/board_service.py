from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.board import Board
from app.schemas.board import BoardCreate, BoardUpdate


async def list_boards(db: AsyncSession, owner_id: int) -> list[Board]:
    result = await db.execute(
        select(Board)
        .where(Board.owner_id == owner_id)
        .order_by(Board.created_at.desc())
    )
    return list(result.scalars().all())


async def get_board(
    db: AsyncSession, board_id: int, owner_id: int
) -> Board | None:
    result = await db.execute(
        select(Board).where(Board.id == board_id, Board.owner_id == owner_id)
    )
    return result.scalar_one_or_none()


async def create_board(
    db: AsyncSession, owner_id: int, data: BoardCreate
) -> Board:
    board = Board(title=data.title.strip(), owner_id=owner_id)
    db.add(board)
    await db.commit()
    await db.refresh(board)
    return board


async def update_board(
    db: AsyncSession, board_id: int, owner_id: int, data: BoardUpdate
) -> Board | None:
    board = await get_board(db, board_id, owner_id)
    if board is None:
        return None
    if data.title is not None:
        board.title = data.title.strip()
    await db.commit()
    await db.refresh(board)
    return board


async def delete_board(
    db: AsyncSession, board_id: int, owner_id: int
) -> bool:
    result = await db.execute(
        delete(Board).where(Board.id == board_id, Board.owner_id == owner_id)
    )
    await db.commit()
    return (result.rowcount or 0) > 0