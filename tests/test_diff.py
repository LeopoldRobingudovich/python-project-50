from pathlib import Path

import pytest

from gendiff.generate_diff import generate_diff

JSON1 = "tests/test_data/file1.json"
JSON2 = "tests/test_data/file2.json"
YML1 = "tests/test_data/file1.yml"
YML2 = "tests/test_data/file2.yml"
JSON3 = "tests/test_data/file3.json"
JSON4 = "tests/test_data/file4.json"
YML3 = "tests/test_data/file3.yml"
YML4 = "tests/test_data/file4.yml"
STYLISH = "stylish"
PLAIN = "plain"
TEST_STYLISH = "expected2.txt"
TEST_PLAIN = "expected3.txt"


def get_test_data_path(filename):
    return Path(__file__).parent / 'test_data' / filename


def read_file(filename):
    return get_test_data_path(filename).read_text()


# №1 аргумент строка: без пробелов через ",", сколько ввел столько и в кортеже
@pytest.mark.parametrize(
    "file1,file2,fmt,expected_file",
    [
        (JSON3, JSON4, STYLISH, TEST_STYLISH),
        (JSON3, JSON4, PLAIN, TEST_PLAIN),
        (YML3, YML4, STYLISH, TEST_STYLISH),
        (YML3, YML4, PLAIN, TEST_PLAIN),
    ],
    ids=['json_stylish', 'json_plain', 'yml_stylish', 'yml_plain'],
)
def test_diff(file1: str, file2: str, fmt: str, expected_file: str):
    diff_str = read_file(expected_file).rstrip('\n')
    assert generate_diff(file1, file2, fmt) == diff_str
