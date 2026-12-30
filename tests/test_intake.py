"""S-001 問い合わせを登録できる。"""

import pytest

from triage.intake import InquiryStore, InvalidInquiry


@pytest.mark.req("S-001")
def test_件名_本文_氏名_連絡先を指定して登録できる():
    store = InquiryStore()
    item = store.register("請求書について", "再発行してほしい", "山田", "yamada@example.com")
    assert item.id == 1 and store.get(1) is item and len(store) == 1


@pytest.mark.req("S-001")
@pytest.mark.parametrize("field", ["subject", "body", "name", "email"])
def test_必須項目が空なら登録しない(field):
    values = {"subject": "件名", "body": "本文", "name": "山田", "email": "yamada@example.com"}
    values[field] = " "
    with pytest.raises(InvalidInquiry):
        InquiryStore().register(**values)


@pytest.mark.req("S-001")
def test_連絡先がメールアドレスの形でなければ登録しない():
    with pytest.raises(InvalidInquiry):
        InquiryStore().register("件名", "本文", "山田", "yamada")
