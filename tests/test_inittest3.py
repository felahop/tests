from src.unittest3 import vote
import pytest

@pytest.mark.parametrize(
    'votes, expected',
    (([1, 2, 1, 4, 1, 6, 8], 1),
     ([1, 2, 1, 4, 1, 6, 8], 2),
    )
)
def test_vote(votes, expected):
    assert vote(votes) == expected, 'Ошибка в подсчёте голосов'