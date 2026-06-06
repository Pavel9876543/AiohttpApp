import os
from datetime import datetime

from aiohttp import web
from sqlalchemy import Integer, String, Text, DateTime, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
)

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+asyncpg://ads_user:ads_password@db:5432/ads_db"
)


# =========================
# DATABASE
# =========================

class Base(DeclarativeBase):
    pass


class Ad(Base):
    __tablename__ = "ads"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )
    owner: Mapped[str] = mapped_column(String(100))

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "created_at": self.created_at.isoformat(),
            "owner": self.owner,
        }


engine = create_async_engine(DATABASE_URL)
Session = async_sessionmaker(engine, expire_on_commit=False)


# =========================
# CREATE
# =========================

async def create_ad(request):
    data = await request.json()

    async with Session() as session:
        ad = Ad(
            title=data["title"],
            description=data["description"],
            owner=data["owner"],
        )

        session.add(ad)
        await session.commit()
        await session.refresh(ad)

        return web.json_response(ad.to_dict(), status=201)


# =========================
# READ
# =========================

async def get_ad(request):
    ad_id = int(request.match_info["ad_id"])

    async with Session() as session:
        ad = await session.get(Ad, ad_id)

        if not ad:
            return web.json_response(
                {"error": "Ad not found"},
                status=404
            )

        return web.json_response(ad.to_dict())


# =========================
# UPDATE
# =========================

async def update_ad(request):
    ad_id = int(request.match_info["ad_id"])
    data = await request.json()

    async with Session() as session:
        ad = await session.get(Ad, ad_id)

        if not ad:
            return web.json_response(
                {"error": "Ad not found"},
                status=404
            )

        ad.title = data.get("title", ad.title)
        ad.description = data.get("description", ad.description)
        ad.owner = data.get("owner", ad.owner)

        await session.commit()

        return web.json_response(ad.to_dict())


# =========================
# DELETE
# =========================

async def delete_ad(request):
    ad_id = int(request.match_info["ad_id"])

    async with Session() as session:
        ad = await session.get(Ad, ad_id)

        if not ad:
            return web.json_response(
                {"error": "Ad not found"},
                status=404
            )

        await session.delete(ad)
        await session.commit()

        return web.json_response(
            {"message": "Ad deleted"}
        )


# =========================
# ROOT
# =========================

async def index(request):
    return web.json_response(
        {"status": "API running in Docker"}
    )


# =========================
# STARTUP
# =========================

async def on_startup(app):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


app = web.Application()

app.router.add_get("/", index)

app.router.add_post("/ads", create_ad)
app.router.add_get("/ads/{ad_id}", get_ad)
app.router.add_put("/ads/{ad_id}", update_ad)
app.router.add_delete("/ads/{ad_id}", delete_ad)

app.on_startup.append(on_startup)

if __name__ == "__main__":
    web.run_app(app, host="0.0.0.0", port=5000)