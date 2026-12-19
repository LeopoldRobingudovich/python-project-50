# форматирует value в нужный форматированный вид:
def format_value(value: str | int | float | bool | dict | None) -> str:
    if isinstance(value, bool):
        return str(value).lower()
    elif value is None:
        return "null"
    elif isinstance(value, dict):
        return f"[complex value]"
    elif isinstance(value, str):
        return f"'{value}'"
    else:
        return str(value)


# Вторая: собирает строку-хвост в виде строки:
def get_formated_sublines(node: dict) -> str:
    old_value = format_value(node.get("old_value"))
    new_value = format_value(node.get("new_value"))
    value = format_value(node.get("value"))

    type_node = node["type"]

    changed = f" was updated. From {old_value} to {new_value}"
    added = f" was added with value: {value}"
    dict_nodes = {
        "added": added,
        "removed": " was removed",
        "changed": changed,
    }
    return dict_nodes[type_node]


# Третья функция; принимает список словарей, собирает строку-голову и
# возвращает список строк.
def walk_to_list(tree: list, path: str) -> list[str]:
    list_of_string = []
    for elem in tree:
        root = elem["key"]
        path_root_child = path + "." + root

        if elem["type"] == "nested":
            list_of_string.extend(
                walk_to_list(elem["children"], path_root_child)
            )
        elif elem["type"] == "unchanged":
            continue
        elif elem["type"] != "nested":
            head = f"Property '{path_root_child[1:]}'"
            tail = get_formated_sublines(elem)
            final_str = head + tail
            list_of_string.append(final_str)

    return list_of_string


# Четвертая склевает итоговую форматированную строку:
def get_plain_str(tree_diff) -> str:
    list_of_string = walk_to_list(tree_diff, "")
    result_str = "\n".join(list_of_string)
    return result_str


# print(get_plain_str())
