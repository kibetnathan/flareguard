from datetime import datetime
from typing import TYPE_CHECKING, Optional

from sqlalchemy import JSON, Boolean, Column, DateTime, ForeignKey, Integer, String, func
from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from models.domain import Domain


class Assessment(SQLModel, table=True):
    __tablename__ = "assessments"

    id: str = Field(sa_column=Column(String(36), primary_key=True))
    domain_id: int | None = Field(
        default=None,
        sa_column=Column(ForeignKey("domains.id", ondelete="SET NULL"), index=True, nullable=True),
    )
    hostname: str = Field(sa_column=Column(String(255), index=True, nullable=False))
    registrable_domain: str | None = Field(
        default=None, sa_column=Column(String(255), nullable=True, index=True)
    )
    scheme: str = Field(sa_column=Column(String(8), nullable=False))
    is_ip: bool = Field(default=False, sa_column=Column(Boolean, nullable=False))
    url_hash: str = Field(sa_column=Column(String(64), index=True, nullable=False))
    path: str | None = Field(default=None, sa_column=Column(String(512), nullable=True))
    status: str = Field(sa_column=Column(String(16), nullable=False))
    score: int = Field(sa_column=Column(Integer, nullable=False))
    verdict: str = Field(sa_column=Column(String(16), nullable=False))
    confidence: str = Field(sa_column=Column(String(16), nullable=False))
    provider_results: list | None = Field(default=None, sa_column=Column(JSON, nullable=True))
    recommendations: list | None = Field(default=None, sa_column=Column(JSON, nullable=True))
    analyzed_at: datetime = Field(sa_column=Column(DateTime(timezone=True), nullable=False))
    cache_expires_at: datetime | None = Field(
        default=None, sa_column=Column(DateTime(timezone=True), nullable=True, index=True)
    )
    created_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    )

    domain: Optional["Domain"] = Relationship(back_populates="assessments")  # noqa: UP045
    signals: list["AssessmentSignal"] = Relationship(
        back_populates="assessment",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"},
    )


class AssessmentSignal(SQLModel, table=True):
    __tablename__ = "assessment_signals"

    id: int | None = Field(default=None, primary_key=True)
    assessment_id: str = Field(
        sa_column=Column(
            ForeignKey("assessments.id", ondelete="CASCADE"), index=True, nullable=False
        )
    )
    code: str = Field(sa_column=Column(String(64), nullable=False))
    category: str = Field(sa_column=Column(String(32), nullable=False))
    severity: str = Field(sa_column=Column(String(16), nullable=False))
    score: int = Field(sa_column=Column(Integer, nullable=False))
    message: str = Field(sa_column=Column(String(512), nullable=False))
    created_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    )

    assessment: Optional["Assessment"] = Relationship(back_populates="signals")  # noqa: UP045
