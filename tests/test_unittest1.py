from src.unittest1 import discriminant, solution
import pytest

@pytest.mark.parametrize(
    'numbers, resolve',
    (((1, -11, -152), (19, -8)),
     ((1, -6, 9), (3)),
     ((4, 5, 7), ('корней нет')))
)

def test_solution(numbers, resolve):
    assert solution(*numbers) == resolve