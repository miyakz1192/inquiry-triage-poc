import datetime as dt

import pytest

from triage.retention import is_expired


@pytest.mark.req("S-006")
def test_保存期間を過ぎたら削除の対象():
    received = dt.date(2025, 1, 1)
    assert not is_expired(received, dt.date(2026, 1, 1))
    assert is_expired(received, dt.date(2026, 1, 2))
