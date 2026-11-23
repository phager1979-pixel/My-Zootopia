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


def get_animal_fields(animal_obj):
    """ Returns a list of (label, value) pairs for an animal.
    Fields that do not exist are skipped. """
    characteristics = animal_obj.get("characteristics", {})
    taxonomy = animal_obj.get("taxonomy", {})
    locations = animal_obj.get("locations", [])

    fields = []
    if "scientific_name" in taxonomy:
        fields.append(("Scientific name", taxonomy["scientific_name"]))
    if "diet" in characteristics:
        fields.append(("Diet", characteristics["diet"]))
    if locations:
        fields.append(("Location", " and ".join(locations)))
    if "type" in characteristics:
        fields.append(("Type", characteristics["type"]))
    if "skin_type" in characteristics:
        fields.append(("Skin type", characteristics["skin_type"]))
    if "lifespan" in characteristics:
        fields.append(("Lifespan", characteristics["lifespan"]))
    return fields


def serialize_animal(animal_obj):
    """ Serializes a single animal into an HTML card (<li> element).
    Every field is placed in its own list item. """
    output = '<li class="cards__item">\n'
    if "name" in animal_obj:
        output += f'  <div class="card__title">{animal_obj["name"]}</div>\n'
    output += '  <div class="card__text">\n'
    output += '    <ul class="card__fields">\n'
    for label, value in get_animal_fields(animal_obj):
        output += (f'      <li class="card__field"><strong>{label}:</strong> '
                   f'{value}</li>\n')
    output += "    </ul>\n"
    output += "  </div>\n"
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
