from sqlmodel import SQLModel

# Deterministic constraint naming keeps Alembic migrations stable across databases.
NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}
SQLModel.metadata = SQLModel.metadata  # ensure instantiated
SQLModel.metadata.naming_convention = NAMING_CONVENTION

from models.assessment import Assessment, AssessmentSignal  # noqa: E402
from models.brand import Brand, BrandDomain  # noqa: E402
from models.domain import Domain  # noqa: E402
from models.indicator import ThreatIndicator  # noqa: E402

__all__ = [
    "Assessment",
    "AssessmentSignal",
    "Brand",
    "BrandDomain",
    "Domain",
    "ThreatIndicator",
]
