"""問い合わせの5分類と、キーワードによる自動振り分け。"""

from __future__ import annotations

CATEGORIES = ["製品", "請求", "技術", "契約", "その他"]

KEYWORDS = {
    "製品": ["製品", "商品", "機能", "使い方"],
    "請求": ["請求", "支払", "料金", "領収書"],
    "技術": ["エラー", "障害", "動かない", "ログイン"],
    "契約": ["契約", "解約", "更新", "プラン"],
}


def classify(text: str) -> str:
    """本文に最初に当てはまったキーワードの分類を返す。どれにも当たらなければ「その他」。"""
    for category, words in KEYWORDS.items():
        if any(w in text for w in words):
            return category
    return "その他"
