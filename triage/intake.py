"""問い合わせの受付（登録）。

受付 API の中身にあたる。件名・本文・氏名・連絡先（メールアドレス）を受け取り、
問い合わせとして登録する。PoC なので保存先はメモリ上の辞書にする。
"""

from __future__ import annotations

import datetime as dt
import re
from dataclasses import dataclass, field
from itertools import count

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class InvalidInquiry(ValueError):
    """登録できない問い合わせ（必須項目の欠け、連絡先の形式違い）。"""


@dataclass
class Inquiry:
    id: int
    subject: str
    body: str
    name: str
    email: str
    received_at: dt.datetime = field(default_factory=dt.datetime.now)


class InquiryStore:
    """登録した問い合わせを持つ。"""

    def __init__(self) -> None:
        self._items: dict[int, Inquiry] = {}
        self._ids = count(1)

    def register(self, subject: str, body: str, name: str, email: str) -> Inquiry:
        """問い合わせを登録し、番号の付いた問い合わせを返す。"""
        values = {"件名": subject, "本文": body, "氏名": name, "連絡先": email}
        missing = [k for k, v in values.items() if not (v or "").strip()]
        if missing:
            raise InvalidInquiry(f"必須項目が空: {'、'.join(missing)}")
        if not EMAIL_RE.match(email.strip()):
            raise InvalidInquiry(f"連絡先がメールアドレスの形ではない: {email}")
        item = Inquiry(next(self._ids), subject.strip(), body.strip(), name.strip(), email.strip())
        self._items[item.id] = item
        return item

    def get(self, inquiry_id: int) -> Inquiry | None:
        return self._items.get(inquiry_id)

    def __len__(self) -> int:
        return len(self._items)
