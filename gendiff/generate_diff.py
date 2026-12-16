from gendiff.parsers import parse_file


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


def recursive_tree_diff(data1, data2):
    keys1 = data1.keys()
    keys2 = data2.keys()
    combined_keys = sorted(keys1 | keys2)
    return [get_dict(data1, data2, key) for key in combined_keys]


def generate_diff(file_path1: str, file_path2: str) -> str:
    data1: dict = parse_file(file_path1)
    data2: dict = parse_file(file_path2)
    return recursive_tree_diff(data1, data2)


print(generate_diff('tests/test_data/file3.json', 'tests/test_data/file4.json'))
