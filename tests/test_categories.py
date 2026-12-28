from triage.categories import CATEGORIES, classify


def test_分類は5つ():
    assert CATEGORIES == ["製品", "請求", "技術", "契約", "その他"]


def test_キーワードで振り分ける():
    assert classify("請求書の金額が違います") == "請求"
    assert classify("ログインできません") == "技術"
    assert classify("こんにちは") == "その他"
