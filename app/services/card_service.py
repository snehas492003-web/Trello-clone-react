from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.card import Card
from app.schemas.card import CardCreate, CardUpdate
from app.services import list_service


async def list_cards(
    db: AsyncSession, board_id: int, list_id: int, owner_id: int
) -> list[Card] | None:
    if await list_service.get_list(db, board_id, list_id, owner_id) is None:
        return None
    result = await db.execute(
        select(Card)
        .where(Card.list_id == list_id)
        .order_by(Card.position.asc(), Card.id.asc())
    )
    return list(result.scalars().all())


async def get_card(
    db: AsyncSession, board_id: int, list_id: int, card_id: int, owner_id: int
) -> Card | None:
    if await list_service.get_list(db, board_id, list_id, owner_id) is None:
        return None
    result = await db.execute(
        select(Card).where(Card.id == card_id, Card.list_id == list_id)
    )
    return result.scalar_one_or_none()


async def create_card(
    db: AsyncSession,
    board_id: int,
    list_id: int,
    owner_id: int,
    data: CardCreate,
) -> Card | None:
    if await list_service.get_list(db, board_id, list_id, owner_id) is None:
        return None
    row = Card(
        list_id=list_id,
        title=data.title.strip(),
        description=data.description.strip() if data.description else None,
        position=data.position,
    )
    db.add(row)
    await db.commit()
    await db.refresh(row)
    return row


async def update_card(
    db: AsyncSession,
    board_id: int,
    list_id: int,
    card_id: int,
    owner_id: int,
    data: CardUpdate,
) -> Card | None:
    row = await get_card(db, board_id, list_id, card_id, owner_id)
    if row is None:
        return None

    if data.list_id is not None and data.list_id != row.list_id:
        if await list_service.get_list(db, board_id, data.list_id, owner_id) is None:
            return None
        row.list_id = data.list_id

    if data.title is not None:
        row.title = data.title.strip()
    if data.description is not None:
        row.description = (
            data.description.strip() if data.description.strip() else None
        )
    if data.position is not None:
        row.position = data.position

    await db.commit()
    await db.refresh(row)
    return row


async def delete_card(
    db: AsyncSession,
    board_id: int,
    list_id: int,
    card_id: int,
    owner_id: int,
) -> bool:
    row = await get_card(db, board_id, list_id, card_id, owner_id)
    if row is None:
        return False
    await db.delete(row)
    await db.commit()
    return True