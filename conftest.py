"""テストに要件 ID のタグを付ける仕組み。

@pytest.mark.req("S-002") と書くと、JUnit XML の testcase に property name="req" が入り、
要求管理DB（reqdb tests）がテストと要件をつなげられる。
"""

import pytest


def pytest_configure(config):
    config.addinivalue_line("markers", "req(*ids): このテストが確かめる要件の ID")


def pytest_collection_modifyitems(items):
    for item in items:
        ids = [i for m in item.iter_markers("req") for i in m.args]
        if ids:
            item.user_properties.append(("req", ",".join(dict.fromkeys(ids))))
