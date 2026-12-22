from gendiff.cli import parse_cli_args

# from gendiff.formatters.stylish import get_stylish_str
from gendiff.generate_diff import generate_diff, recursive_tree_diff
from gendiff.parsers import parse_file

__all__ = (
    "generate_diff",
    # "get_stylish_str",
    "parse_cli_args",
    "parse_file",
    "recursive_tree_diff",
)
