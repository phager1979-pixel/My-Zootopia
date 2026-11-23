import json

TEMPLATE_FILE = "animals_template.html"
DATA_FILE = "animals_data.json"
OUTPUT_FILE = "animals.html"
PLACEHOLDER = "__REPLACE_ANIMALS_INFO__"
UNKNOWN_SKIN_TYPE = "Unknown"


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


def get_skin_type(animal_obj):
    """ Returns the skin type of an animal.
    Animals without the field are grouped as UNKNOWN_SKIN_TYPE. """
    characteristics = animal_obj.get("characteristics", {})
    return characteristics.get("skin_type", UNKNOWN_SKIN_TYPE)


def get_skin_types(animals_data):
    """ Returns all available skin types, sorted alphabetically """
    return sorted({get_skin_type(animal) for animal in animals_data})


def ask_for_skin_type(skin_types):
    """ Shows the available skin types and asks the user to choose one.
    Repeats the question until a valid skin type is entered. """
    print("Available skin types:")
    for skin_type in skin_types:
        print(f"- {skin_type}")

    lookup = {skin_type.lower(): skin_type for skin_type in skin_types}
    while True:
        choice = input("Enter a skin type: ").strip().lower()
        if choice in lookup:
            return lookup[choice]
        print("Invalid skin type, please choose one from the list.")


def filter_by_skin_type(animals_data, skin_type):
    """ Returns only the animals with the given skin type """
    return [animal for animal in animals_data
            if get_skin_type(animal) == skin_type]


def main():
    animals_data = load_data(DATA_FILE)
    skin_type = ask_for_skin_type(get_skin_types(animals_data))
    selected_animals = filter_by_skin_type(animals_data, skin_type)

    template = read_template(TEMPLATE_FILE)
    animals_info = get_animals_info(selected_animals)
    write_html(OUTPUT_FILE, template.replace(PLACEHOLDER, animals_info))
    print(f"Website was successfully generated to the file {OUTPUT_FILE} "
          f"({len(selected_animals)} animals with skin type {skin_type}).")


if __name__ == "__main__":
    main()
