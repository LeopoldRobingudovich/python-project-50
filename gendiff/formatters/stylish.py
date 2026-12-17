def flatten(tree):
    result = []

    def walk(node):
        for elem in node:
            if isinstance(elem, list):
                walk(elem)
            else:
                result.append(elem)

    walk(tree)
    return result


# форматирует True, False, None:
def format_value(value: str | int | float | bool | None) -> str:
    if isinstance(value, bool):
        return str(value).lower()
    elif value is None:
        return "null"
    else:
        return str(value)


# функция, принимающая ТОЛЬКО словарь для двух случаев:
# только рекурсия для вложенного словаря и просто строка с плоским словарем:
# Первая; принимает словарь, возвращает список строк. Полностью написана.
def walk_to_dict(node: dict, depth: int) -> list[str]:
    result_list = []
    for key, value in node.items():
        indentation = f"{'    ' * depth}"
        if isinstance(node[key], dict):
            part_with_keys = f"{indentation}{key}: {{"
            mid_part = walk_to_dict(node[key], depth + 1)
            part_with_values = f"{indentation}}}"
            result_list.append([part_with_keys, mid_part, part_with_values])
        else:
            result_list.append(f"{indentation}{key}: {format_value(value)}")

    flatten_result = flatten(result_list)
    return flatten_result


# собирает подстроки со знаками: блин не пойму что она в общем делает :)
# сокращает код ?:)
def get_sign_lines(key: str, type_node: str, value, depth: int) -> list[str]:
    indentation = f"{('    ' * depth)[:-2]}"
    part_with_keys = f"{key}:"
    part_with_values = f" {format_value(value)}"
    dict_signs = {
        "added": "+ ",
        "removed": "- ",
        "unchanged": "  ",
        "old_value": "- ",
        "new_value": "+ ",
    }
    sign = dict_signs[type_node]

    if not isinstance(value, dict):
        return indentation + sign + part_with_keys + part_with_values
    else:
        result_walk_to_dict = walk_to_dict(value, depth + 1)
        tail = [*result_walk_to_dict, f"{indentation}  }}"]
        return [f"{indentation}{sign}{part_with_keys} {{", *tail]


# вторая, на входе только словарь(в нем нет ключей nested), возвращает список
# со знаками
def get_list_with_sign(node: dict, depth: int) -> str | list[str]:  # ruff: ignore[complex-structure]
    result_list = []
    if node["type"] == "changed":
        if not isinstance(node["old_value"], dict):
            result_list.append(
                get_sign_lines(
                    node["key"], "old_value", node["old_value"], depth
                )
            )
        else:
            result_list.extend(
                get_sign_lines(
                    node["key"], "old_value", node["old_value"], depth
                )
            )
        if not isinstance(node["new_value"], dict):
            result_list.append(
                get_sign_lines(
                    node["key"], "new_value", node["new_value"], depth
                )
            )
        else:
            result_list.extend(
                get_sign_lines(
                    node["key"], "new_value", node["new_value"], depth
                )
            )
    elif not isinstance(node["value"], dict):
        #  {"key": "follow", "type": "added", "value": False},
        #  + follow: false # Добавлена
        if node["type"] == "added":
            result_list.append(
                get_sign_lines(node["key"], "added", node["value"], depth)
            )
        elif node["type"] == "removed":
            result_list.append(
                get_sign_lines(node["key"], "removed", node["value"], depth)
            )
        elif node["type"] == "unchanged":
            result_list.append(
                get_sign_lines(node["key"], "unchanged", node["value"], depth)
            )
    elif isinstance(node["value"], dict):
        if node["type"] == "added":
            result_list.extend(
                get_sign_lines(node["key"], "added", node["value"], depth)
            )
        elif node["type"] == "removed":
            result_list.extend(
                get_sign_lines(node["key"], "removed", node["value"], depth)
            )
        elif node["type"] == "unchanged":
            result_list.extend(
                get_sign_lines(node["key"], "unchanged", node["value"], depth)
            )

    return result_list


# Третья функция; принимает список словарей, возвращает список строк.
def walk_to_list(tree: list, depth: int) -> list[str]:
    list_of_string = []
    indentation = f"{('    ' * depth)[:-2]}"

    for elem in tree:
        part_with_keys = f"{elem['key']}:"
        if elem["type"] == "nested":
            result_walk_to_list = walk_to_list(elem["children"], depth + 1)
            tail = [*result_walk_to_list, f"{indentation}  }}"]
            list_of_string.extend(
                [f"{indentation}  {part_with_keys} {{", *tail]
            )
        elif elem["type"] != "nested":
            list_of_string.extend(get_list_with_sign(elem, depth))

    return list_of_string


data1 = {"key": "follow", "type": "added", "value": False}
data2 = {"key": "setting5", "type": "added", "value": {"key5": "value5"}}
data3 = {
    "key": "nest",
    "type": "changed",
    "old_value": {"key": "value"},
    "new_value": "str",
}
data4 = {
    "key": "setting3",
    "type": "changed",
    "old_value": True,
    "new_value": None,
}


# Четвертая склевает итоговую форматированную строку:
def get_stylish_str(tree_diff: list[dict]) -> str:
    list_of_string = walk_to_list(tree_diff, 1)
    result_str = "{\n" + "\n".join(list_of_string) + "\n}"
    return result_str
