import json


def get_json_str(tree_diff: list[dict]) -> str:
    return json.dumps(tree_diff, indent=4)
