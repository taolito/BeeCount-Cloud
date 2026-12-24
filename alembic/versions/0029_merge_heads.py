"""merge local 0022_backfill_tx_category_sync_id with upstream 0028_account_billing_day_rule

Revision ID: 0029_merge_heads
Revises: 0022_backfill_tx_category_sync_id, 0028_account_billing_day_rule
Create Date: 2026-12-24
"""

revision = "0029_merge_heads"
down_revision = ("0022_backfill_tx_category_sync_id", "0028_account_billing_day_rule")
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
