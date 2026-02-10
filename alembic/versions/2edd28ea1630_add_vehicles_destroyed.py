"""add vehicles_destroyed

Revision ID: 2edd28ea1630
Revises: f80b6dc2833a
Create Date: 2024-10-10 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '2edd28ea1630'
down_revision = 'f80b6dc2833a'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column('player_stats', sa.Column('vehicles_destroyed', sa.Integer(), server_default=sa.text('0'), nullable=False))


def downgrade():
    op.drop_column('player_stats', 'vehicles_destroyed')
