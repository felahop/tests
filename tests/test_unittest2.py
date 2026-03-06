from src.unittest2 import get_name, get_directory, add
import pytest


@pytest.mark.parametrize(
    'number, name',
    (('10006', 'Аристарх Павлов'),
     ('12224354232', "Документ не найден"),)
)
def test_get_name(number, name):
    assert get_name(number) == name

@pytest.mark.parametrize(
    'number, directory',
    (('10006', '2'),
     ('12224354232', "Полки с таким документом не найдено"),)
)
def test_get_directory(number, directory):
    assert get_directory(number) == directory