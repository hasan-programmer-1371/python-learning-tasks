import json


# Save calculation results in JSON file
def save_results(data, filename):

    with open(filename, "w", encoding="utf-8") as file:

        json.dump(  data, file, indent=4,ensure_ascii=False)