import json

TEMPLATE_FILE = "animals_template.html"
DATA_FILE = "animals_data.json"
OUTPUT_FILE = "animals.html"
PLACEHOLDER = "__REPLACE_ANIMALS_INFO__"


def load_data(file_path):
    """ Loads a JSON file """
    with open(file_path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def read_template(file_path):
    """ Reads the HTML template and returns it as string """
    with open(file_path, "r", encoding="utf-8") as handle:
        return handle.read()


def write_html(file_path, content):
    """ Writes the generated HTML content to a file """
    with open(file_path, "w", encoding="utf-8") as handle:
        handle.write(content)


def serialize_animal(animal_obj):
    """ Serializes a single animal into an HTML card (<li> element).
    Fields that do not exist are skipped. """
    characteristics = animal_obj.get("characteristics", {})
    locations = animal_obj.get("locations", [])

    output = '<li class="cards__item">\n'
    if "name" in animal_obj:
        output += f'  <div class="card__title">{animal_obj["name"]}</div>\n'
    output += '  <p class="card__text">\n'
    if "diet" in characteristics:
        output += (f"      <strong>Diet:</strong> "
                   f"{characteristics['diet']}<br/>\n")
    if locations:
        output += f"      <strong>Location:</strong> {locations[0]}<br/>\n"
    if "type" in characteristics:
        output += (f"      <strong>Type:</strong> "
                   f"{characteristics['type']}<br/>\n")
    output += "  </p>\n"
    output += "</li>\n"
    return output


def get_animals_info(animals_data):
    """ Returns all animals as HTML cards in one string """
    output = ""
    for animal_obj in animals_data:
        output += serialize_animal(animal_obj)
    return output


def main():
    animals_data = load_data(DATA_FILE)
    template = read_template(TEMPLATE_FILE)
    animals_info = get_animals_info(animals_data)
    write_html(OUTPUT_FILE, template.replace(PLACEHOLDER, animals_info))


if __name__ == "__main__":
    main()
