"""add content column to posts table

Revision ID: 512e8077f128
Revises: 27c4141358d0
Create Date: 2026-06-05 21:25:13.639944

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '512e8077f128'
down_revision: Union[str, Sequence[str], None] = '27c4141358d0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade():
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    pass
