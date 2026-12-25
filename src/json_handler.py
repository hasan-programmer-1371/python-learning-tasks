import json
import os


def save_results(data, filename):

    file_path = os.path.join(
        os.path.dirname(__file__),
        filename
    )

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)