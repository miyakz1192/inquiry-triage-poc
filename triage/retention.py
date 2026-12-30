"""個人情報（氏名・連絡先）の保存期間。"""

from __future__ import annotations

import datetime as dt

# req: S-006  個人情報保護規程 第12条
RETENTION_DAYS = 365


def days_since(received_on: dt.date, today: dt.date) -> int:
    """受付日から何日たったか。"""
    return (today - received_on).days


def is_expired(received_on: dt.date, today: dt.date) -> bool:
    """受付日から保存期間を過ぎていれば True。過ぎたものは削除の対象になる。"""
    return days_since(received_on, today) > RETENTION_DAYS
