from gendiff.cli import parse_cli_args
from gendiff.generate_diff import generate_diff
from gendiff.parsers import parse_file
from gendiff.formatters.stylish import get_stylish_str

__all__ = (
    "generate_diff",
    "get_stylish_str",
    "parse_cli_args",
    "parse_file",
)
