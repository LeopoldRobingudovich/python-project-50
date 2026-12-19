from gendiff.formatters.plain import get_plain_str
from gendiff.formatters.stylish import get_stylish_str

# from gendiff.formatters.plain import get_json_str
from gendiff.parsers import parse_file


# создает узлы для дерева отличий в виде словарей
def get_dict(data1, data2, key: str) -> dict:
    if (key in data1 and key in data2) and (
        type(data1[key]) is dict and type(data2[key]) is dict
    ):
        node = {
            "key": key,
            "type": "nested",
            "children": recursive_tree_diff(data1[key], data2[key]),
        }
    elif (key in data1 and key in data2) and (data1[key] == data2[key]):
        node = {
            "key": key,
            "type": "unchanged",
            "value": data1[key],
        }
    elif (key in data1 and key in data2) and (data1[key] != data2[key]):
        node = {
            "key": key,
            "type": "changed",
            "old_value": data1[key],
            "new_value": data2[key],
        }
    elif key in data1 and key not in data2:
        node = {
            "key": key,
            "type": "removed",
            "value": data1[key],
        }
    else:
        node = {
            "key": key,
            "type": "added",
            "value": data2[key],
        }
    return node


# получает узлы и возвращает дерево отличий в виде списка словарей
def recursive_tree_diff(data1: dict, data2: dict) -> list[dict]:
    keys1 = data1.keys()
    keys2 = data2.keys()
    combined_keys = sorted(keys1 | keys2)
    return [get_dict(data1, data2, key) for key in combined_keys]


# возвращает финальную отформатированную строку по заданию(не понятно
# почему форматтер сразу не вызывается в скрипте, что такого-то ?)
# саму строку тащит из formatters/stylish.py
def generate_diff(
    file_path1: str, file_path2: str, format_name: str = 'stylish'
) -> str:
    data1: dict = parse_file(file_path1)
    data2: dict = parse_file(file_path2)
    match format_name:
        case "plain":
            return get_plain_str(recursive_tree_diff(data1, data2))
        # case "json":
        #     return get_json_str(recursive_tree_diff(data1, data2))

        case "stylish":
            return get_stylish_str(recursive_tree_diff(data1, data2))
        case _:
            raise ValueError(f"Unknown format: {format_name}")
