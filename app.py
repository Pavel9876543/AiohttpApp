import os
from datetime import datetime

from aiohttp import web
from sqlalchemy import Integer, String, Text, DateTime, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
)

import bcrypt
import jwt

from datetime import datetime, timedelta

from sqlalchemy import (
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey,
    select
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

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

class Ad(Base):
    __tablename__ = "ads"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )
    owner_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "created_at": self.created_at.isoformat(),
            "owner_id": self.owner_id,
        }


engine = create_async_engine(DATABASE_URL)
Session = async_sessionmaker(engine, expire_on_commit=False)

SECRET_KEY = (
    "my_super_secret_jwt_key_for_netology_2026"
)


def hash_password(password):
    return bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    ).decode()


def check_password(
        password,
        password_hash):

    return bcrypt.checkpw(
        password.encode(),
        password_hash.encode()
    )

def generate_token(user_id):

    payload = {
        "user_id": user_id,
        "exp": datetime.utcnow() + timedelta(days=1)
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm="HS256"
    )
async def get_current_user(request):

    auth = request.headers.get("Authorization")

    if not auth:
        raise web.HTTPUnauthorized(
            text="Authorization header required"
        )

    parts = auth.split()

    if len(parts) != 2:
        raise web.HTTPUnauthorized(
            text="Authorization header must be: Bearer <token>"
        )

    scheme, token = parts

    if scheme != "Bearer":
        raise web.HTTPUnauthorized(
            text="Bearer token required"
        )

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=["HS256"]
        )
    except jwt.ExpiredSignatureError:
        raise web.HTTPUnauthorized(
            text="Token expired"
        )
    except jwt.InvalidTokenError:
        raise web.HTTPUnauthorized(
            text="Invalid token"
        )

    return payload["user_id"]

# =========================
# CREATE
# =========================

async def create_ad(request):
    data = await request.json()

    async with Session() as session:
        user_id = await get_current_user(
            request
        )

        ad = Ad(
            title=data["title"],
            description=data["description"],
            owner_id=user_id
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
        user_id = await get_current_user(
            request
        )

        if ad.owner_id != user_id:
            raise web.HTTPForbidden(
                text="Only owner can edit ad"
            )

        if not ad:
            return web.json_response(
                {"error": "Ad not found"},
                status=404
            )

        ad.title = data.get("title", ad.title)
        ad.description = data.get("description", ad.description)

        await session.commit()

        return web.json_response(ad.to_dict())


# =========================
# DELETE
# =========================

async def delete_ad(request):
    ad_id = int(request.match_info["ad_id"])

    async with Session() as session:
        ad = await session.get(Ad, ad_id)
        user_id = await get_current_user(
            request
        )

        if ad.owner_id != user_id:
            raise web.HTTPForbidden(
                text="Only owner can delete ad"
            )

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

async def create_user(request):

    data = await request.json()

    async with Session() as session:

        user = User(
            email=data["email"],
            password_hash=hash_password(
                data["password"]
            )
        )

        session.add(user)

        await session.commit()

        return web.json_response(
            {"status": "user created"},
            status=201
        )

async def login(request):

    data = await request.json()

    async with Session() as session:

        result = await session.execute(
            select(User).where(
                User.email == data["email"]
            )
        )

        user = result.scalar_one_or_none()

        if not user:
            raise web.HTTPUnauthorized()

        if not check_password(
                data["password"],
                user.password_hash):
            raise web.HTTPUnauthorized()

        token = generate_token(
            user.id
        )

        return web.json_response({
            "token": token
        })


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
app.router.add_post(
    "/users",
    create_user
)

app.router.add_post(
    "/login",
    login
)

app.on_startup.append(on_startup)

if __name__ == "__main__":
    web.run_app(app, host="0.0.0.0", port=5000)