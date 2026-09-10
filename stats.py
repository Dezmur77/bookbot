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
