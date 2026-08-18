from utils.paginate import paginate


def test_paginate_middle_page():
    items = list(range(10))
    assert paginate(items, offset=0, limit=4) == [0, 1, 2, 3]
    assert paginate(items, offset=4, limit=4) == [4, 5, 6, 7]


def test_paginate_last_page_partial():
    items = list(range(10))
    result = paginate(items, offset=8, limit=4)
    assert result == [8, 9]
