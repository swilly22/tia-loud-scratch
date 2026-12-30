from calc import add, sub


def test_add():
    assert add(1, 2) == 3


def test_sub():
    assert sub(3, 1) == 2


def test_f1():
    from calc import f1
    assert f1() == 1


def test_f2():
    from calc import f2
    assert f2() == 2


def test_f3():
    from calc import f3
    assert f3() == 3
