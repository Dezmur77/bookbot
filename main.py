def get_book_text(filepath: str) -> str:
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def get_word_count(file: str) -> int:
    wordcount = len(file.split())
    return wordcount
    
def main():
    text = get_book_text("books/frankenstein.txt")
    wordcount = get_word_count(text)
    print(f"Found {wordcount} total words")

main()
