"""add phone numner new column

Revision ID: 6033776e4c36
Revises: da505593dde8
Create Date: 2026-02-17 13:09:29.906180

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision: str = '6033776e4c36'
down_revision: Union[str, Sequence[str], None] = 'da505593dde8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('users', sa.Column('phone', mysql.VARCHAR(length=20), nullable=True))


def downgrade() -> None:
    op.drop_column('users', 'phone')
