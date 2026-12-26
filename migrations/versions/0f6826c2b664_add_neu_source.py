"""add neu source

Revision ID: 0f6826c2b664
Revises: f4734b5bb803
Create Date: 2026-12-25 21:22:41.801981

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0f6826c2b664'
down_revision: Union[str, None] = 'f4734b5bb803'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.rename_table("voices","voices_old")
    op.create_table("voices",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("uid", sa.String(), nullable=False),
        sa.Column("source", sa.String(), nullable=False),
        sa.CheckConstraint(
            "source IN ('local', 'elevenlabs', 'streamelements', 'pocket', 'neu')",
            name="chk_source_valid_val",
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("name"),
        sa.UniqueConstraint("uid"),
    )
    op.execute(
        """
        INSERT INTO voices (id, name, uid, source)
        SELECT id, name, uid, source FROM voices_old
        """
    )
    op.drop_table("voices_old")


def downgrade() -> None:
    op.execute("DELETE FROM voices WHERE source = 'neu'")
    op.rename_table("voices", "voices_old")
    op.create_table("voices",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("uid", sa.String(), nullable=False),
        sa.Column("source", sa.String(), nullable=False),
        sa.CheckConstraint(
            "source IN ('local', 'elevenlabs', 'streamelements', 'pocket')",
            name="chk_source_valid_val",
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("name"),
        sa.UniqueConstraint("uid"),
    )
    op.execute(
        """
        INSERT INTO voices (id, name, uid, source)
        SELECT id, name, uid, source from voices_old"
        """
    )
    op.drop_table("voices_old")
