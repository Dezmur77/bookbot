from stats import get_word_count, get_character_count

def get_book_text(filepath: str) -> str:
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    text = get_book_text("books/frankenstein.txt")
    wordcount = get_word_count(text)
    print(f"Found {wordcount} total words")
    
    character_count = get_character_count(text)
    for character in character_count:
        print(f"'{character}': {character_count[character]}")

main()
