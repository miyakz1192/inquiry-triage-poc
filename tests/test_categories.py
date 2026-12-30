import pytest

from triage.categories import CATEGORIES, classify


@pytest.mark.req("S-002")
def test_分類は5つ():
    assert CATEGORIES == ["製品", "請求", "技術", "契約", "その他"]


@pytest.mark.req("S-002")
def test_キーワードで振り分ける():
    assert classify("請求書の金額が違います") == "請求"
    assert classify("ログインできません") == "技術"


@pytest.mark.req("S-002", "S-016")
def test_どれにも当たらなければその他():
    assert classify("こんにちは") == "その他"
