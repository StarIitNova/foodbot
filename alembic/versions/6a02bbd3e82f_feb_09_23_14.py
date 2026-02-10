"""feb 09 23:14

Revision ID: 6a02bbd3e82f
Revises:
Create Date: 2026-02-09 23:14:18.584879

"""

from typing import Sequence, Union

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "6a02bbd3e82f"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute("""
    CREATE TABLE user_settings (
        username TEXT PRIMARY KEY,
        foodqr_default TEXT
    )
    """)


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DROP TABLE user_settings")
