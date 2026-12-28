import datetime as dt

from triage.retention import is_expired


def test_保存期間を過ぎたら削除の対象():  # req: S-006
    received = dt.date(2025, 1, 1)
    assert not is_expired(received, dt.date(2026, 1, 1))
    assert is_expired(received, dt.date(2026, 1, 2))
