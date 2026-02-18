"""added name in totos table

Revision ID: 5553ad4220e1
Revises: 6033776e4c36
Create Date: 2026-02-17 13:12:16.635367

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5553ad4220e1'
down_revision: Union[str, Sequence[str], None] = '6033776e4c36'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('todos', sa.Column('name', sa.Integer))



def downgrade() -> None:
    op.drop_column('todos', 'name')
