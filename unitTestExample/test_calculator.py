import pytest
from calculator import add

def test_add():
    assert add(2, 3) == 5
    #assert add(-1, 1) == 0
    #assert add(0, 0) == 0

@pytest.mark.parametrize("a,b,result", [
    (1, 2, 3),
    (1, 1, 2),
    (-1, 1, 0),
])
def test_add_parametrized(a,b,result):
    assert add(a,b) == result
