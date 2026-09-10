def get_word_count(file: str) -> int:
    wordcount = len(file.split())
    return wordcount

def get_character_count(text: str) -> dict[str, int]:
    character_dict = {}
    for character in text:
        lowered_char = character.lower()
        if lowered_char in character_dict:
            character_dict[lowered_char] += 1
        else:
            character_dict[lowered_char] = 1
    return character_dict

def sort_on(vehicle: tuple[str, int]) -> int:
    return vehicle[1]

def chars_dict_to_sorted_list(character_dict: dict[str, int]) -> list[tuple[str, int]]:
    working_list = []
    for key in character_dict:
        working_tuple = (key, character_dict[key])
        working_list.append(working_tuple)
    
    sorted_working_list = sorted(working_list, reverse=True, key=sort_on)

    return sorted_working_list
