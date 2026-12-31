"""enable pgvector

Revision ID: 02154bc44a44
Revises:
Create Date: 2026-12-29 16:08:03.550509

"""

from collections.abc import Sequence

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "02154bc44a44"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute("CREATE EXTENSION vector")


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DROP EXTENSION vector")
