"""add content column to posts table

Revision ID: b1a1df38522e
Revises: 15eec729f1e3
Create Date: 2026-12-14 11:52:35.784378

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b1a1df38522e'
down_revision: Union[str, Sequence[str], None] = '15eec729f1e3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
