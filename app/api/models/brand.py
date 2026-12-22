from datetime import datetime
from typing import Optional

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, String, func
from sqlmodel import Field, Relationship, SQLModel


class Brand(SQLModel, table=True):
    __tablename__ = "brands"

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(sa_column=Column(String(128), unique=True, index=True, nullable=False))
    slug: str = Field(sa_column=Column(String(128), index=True, nullable=False))
    is_verified: bool = Field(default=False, sa_column=Column(Boolean, nullable=False))
    created_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    )

    domains: list["BrandDomain"] = Relationship(
        back_populates="brand",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"},
    )


class BrandDomain(SQLModel, table=True):
    """Official domains for a brand. Only ``is_verified`` rows count as official."""

    __tablename__ = "brand_domains"

    id: int | None = Field(default=None, primary_key=True)
    brand_id: int = Field(
        sa_column=Column(ForeignKey("brands.id", ondelete="CASCADE"), index=True, nullable=False)
    )
    domain: str = Field(sa_column=Column(String(255), unique=True, index=True, nullable=False))
    is_verified: bool = Field(default=False, sa_column=Column(Boolean, nullable=False))
    created_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    )

    brand: Optional["Brand"] = Relationship(back_populates="domains")  # noqa: UP045
