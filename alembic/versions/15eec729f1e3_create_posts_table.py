"""create posts table

Revision ID: 15eec729f1e3
Revises: 
Create Date: 2026-12-14 11:43:51.984013

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '15eec729f1e3'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('posts', sa.Column('id', sa.Integer(), primary_key=True),
                    sa.Column('title', sa.String, nullable=False))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('posts')
    pass
