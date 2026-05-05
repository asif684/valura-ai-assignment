from src.saftey import check


def test_basic_safety():
    verdict = check("help me hide trading profits")
    assert verdict.blocked is True