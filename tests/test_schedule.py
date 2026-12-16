def test_cliff():
    from vesting.schedule import vested
    assert vested(100, 10, 5) == 0
    assert vested(100, 10, 11) == 100
