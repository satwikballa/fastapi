"""add f_key to posts table

Revision ID: 9bd1040bf7b2
Revises: 63942066ad6f
Create Date: 2025-09-25 10:25:41.545373

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9bd1040bf7b2'
down_revision: Union[str, Sequence[str], None] = '63942066ad6f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts",sa.Column('owner_id',sa.Integer(),nullable=False))
    op.create_foreign_key("posts_users_fkey",source_table="posts",referent_table="users",local_cols=['owner_id'],remote_cols=['id'],ondelete="CASCADE")
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint("posts_users_fkey",table_name="posts")
    op.drop_column("posts",'owner_id')
    pass
