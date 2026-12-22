import json


def get_json_str(tree_diff: list[dict]) -> str:
    return json.dumps(tree_diff, indent=4)


# # print(get_json_str(tree))
# print(json.loads(get_json_str(tree)))
