from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from city import models
from city import schemas


async def get_all_cities(db: AsyncSession) -> Sequence[models.DBCity]:
    cities = await db.scalars(select(models.DBCity))

    return cities.all()


async def get_city_by_id(
    db: AsyncSession,
    city_id: int,
) -> models.DBCity | None:
    return await db.get(models.DBCity, city_id)


async def create_city(
    db: AsyncSession,
    city_in: schemas.CityCreate,
) -> models.DBCity:
    pass


async def update_city(
    db: AsyncSession,
    city_id: int,
    city_in: schemas.CityCreate,
) -> models.DBCity | None:
    pass


async def delete_city(db: AsyncSession, city_id: int) -> bool:
    pass
