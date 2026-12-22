from datetime import datetime

from sqlalchemy import Column, DateTime, String, UniqueConstraint, func
from sqlmodel import Field, SQLModel


class ThreatIndicator(SQLModel, table=True):
    """A known-bad indicator from a threat source.

    ``indicator_type`` is one of ``domain``, ``host`` or ``url_hash``. URL-level
    indicators store a sha256 hash so sensitive query strings are never persisted.
    """

    __tablename__ = "threat_indicators"
    __table_args__ = (
        UniqueConstraint(
            "source", "indicator_type", "value", name="uq_threat_indicators_source_type_value"
        ),
    )

    id: int | None = Field(default=None, primary_key=True)
    source: str = Field(sa_column=Column(String(64), index=True, nullable=False))
    indicator_type: str = Field(sa_column=Column(String(16), nullable=False))
    value: str = Field(sa_column=Column(String(255), index=True, nullable=False))
    threat_type: str = Field(sa_column=Column(String(32), nullable=False))
    severity: str | None = Field(default=None, sa_column=Column(String(16), nullable=True))
    first_seen_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    )
    last_seen_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    )
    expires_at: datetime | None = Field(
        default=None, sa_column=Column(DateTime(timezone=True), nullable=True)
    )
    created_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    )
