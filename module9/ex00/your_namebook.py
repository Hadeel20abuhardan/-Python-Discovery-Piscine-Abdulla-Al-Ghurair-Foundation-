#!/usr/bin/env python3

def array_of_names(persons):
    names = []

    for first_name, last_name in persons.items():
        full_name = f"{first_name.capitalize()} {last_name.capitalize()}"
        names.append(full_name)

    return names


if __name__ == "__main__":
    persons = {
        "jean": "valjean",
        "grace": "hopper",
        "xavier": "niel",
        "fifi": "brindacier"
    }

    print(array_of_names(persons))
