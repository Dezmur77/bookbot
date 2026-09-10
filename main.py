from stats import get_word_count, get_character_count, chars_dict_to_sorted_list
import sys

print("Usage: python3 main.py <path_to_book>")

def get_book_text(filepath: str) -> str:
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def print_report(book_path: str, word_count: int, sorted_character_count: list[tuple[str, int]]):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")

    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    
    print("--------- Character Count -------")
    for character in sorted_character_count:
        if not str.isalpha(character[0]):
            continue        
        print(f"{character[0]}: {character[1]}")

def main():
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    wordcount = get_word_count(text)
    #print(f"Found {wordcount} total words")
    
    character_count = get_character_count(text)
    sorted_character_count = chars_dict_to_sorted_list(character_count)
    #for character in sorted_character_count:
    #    print(f"'{character[0]}': {character[1]}")
    #print(sorted_character_count)
    
    print_report(book_path, wordcount, sorted_character_count)
    
main()
