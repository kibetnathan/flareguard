from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Column, DateTime, String, func
from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from models.assessment import Assessment


class Domain(SQLModel, table=True):
    """One row per hostname. Domain-level cache, never created per URL path."""

    __tablename__ = "domains"

    id: int | None = Field(default=None, primary_key=True)
    hostname: str = Field(sa_column=Column(String(255), unique=True, index=True, nullable=False))
    registrable_domain: str | None = Field(
        default=None, sa_column=Column(String(255), index=True, nullable=True)
    )
    is_ip: bool = Field(default=False, sa_column=Column(Boolean, nullable=False))

    # RDAP registration info (reused across assessments within the cache TTL).
    rdap_registered_at: datetime | None = Field(
        default=None, sa_column=Column(DateTime(timezone=True), nullable=True)
    )
    rdap_checked_at: datetime | None = Field(
        default=None, sa_column=Column(DateTime(timezone=True), nullable=True)
    )
    rdap_registrar: str | None = Field(default=None, sa_column=Column(String(255), nullable=True))
    rdap_status: str | None = Field(default=None, sa_column=Column(String(64), nullable=True))

    created_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    )
    updated_at: datetime = Field(
        sa_column=Column(
            DateTime(timezone=True),
            server_default=func.now(),
            onupdate=func.now(),
            nullable=False,
        )
    )

    assessments: list["Assessment"] = Relationship(back_populates="domain")
