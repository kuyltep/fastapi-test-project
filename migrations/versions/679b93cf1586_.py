"""empty message

Revision ID: 679b93cf1586
Revises: abfc68efc363
Create Date: 2025-11-27 21:25:16.116730

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '679b93cf1586'
down_revision: Union[str, Sequence[str], None] = 'abfc68efc363'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
