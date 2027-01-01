"""SUB-031 通知先の部署を決める（S-003 の子要件）。

テストを先に書いた（実装 triage/notify.py はまだない）。要求管理DB では、
このテストの結果を取り込むまで「テスト未実行」と出る。
"""

import pytest


@pytest.mark.req("SUB-031")
def test_分類ごとに決まった担当部署へ通知する():
    from triage.notify import Notifier

    sent = []
    Notifier(send=lambda dept, msg: sent.append(dept)).notify(category="請求", inquiry_id=1)
    assert sent == ["経理部"]


@pytest.mark.req("SUB-031")
def test_担当部署が決まっていない分類は窓口へ通知する():
    from triage.notify import Notifier

    sent = []
    Notifier(send=lambda dept, msg: sent.append(dept)).notify(category="その他", inquiry_id=2)
    assert sent == ["窓口"]
