import json


def load_data(file_path):
    """ Loads a JSON file """
    with open(file_path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def print_animals(animals_data):
    """ Prints name, diet, first location and type of every animal.
    Fields that do not exist are skipped. """
    for animal in animals_data:
        characteristics = animal.get("characteristics", {})
        locations = animal.get("locations", [])

        if "name" in animal:
            print(f"Name: {animal['name']}")
        if "diet" in characteristics:
            print(f"Diet: {characteristics['diet']}")
        if locations:
            print(f"Location: {locations[0]}")
        if "type" in characteristics:
            print(f"Type: {characteristics['type']}")
        print()


def main():
    animals_data = load_data("animals_data.json")
    print_animals(animals_data)


if __name__ == "__main__":
    main()
