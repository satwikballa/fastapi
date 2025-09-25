"""users_table

Revision ID: 63942066ad6f
Revises: ae283ad7753d
Create Date: 2025-09-25 10:18:12.655704

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '63942066ad6f'
down_revision: Union[str, Sequence[str], None] = 'ae283ad7753d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table("users",
                    sa.Column('id',sa.Integer(),nullable=False,primary_key=True),
                    sa.Column('email',sa.String(),nullable=False,unique=True),
                    sa.Column('password',sa.String(),nullable=False),
                    sa.Column('created_at',sa.TIMESTAMP(timezone=True),server_default=sa.text('now()'),nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("users")
    pass
