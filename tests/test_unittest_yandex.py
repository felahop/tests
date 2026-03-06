from src.yandex_disc import folder_creation
import pytest

token = ''

def test_folder_creation_good():
    status = folder_creation(token, folder_name='tests')

    if status == 409:
        raise AssertionError

    assert status == 201