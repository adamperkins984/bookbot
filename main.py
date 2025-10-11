import sys
from stats import get_num_words
from stats import get_num_characters
from stats import pretty_report

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {sys.argv[1]}...")
        print("----------- Word Count ----------")
        get_num_words(sys.argv[1])
        print("--------- Character Count -------")
        get_num_characters(sys.argv[1])
        pretty_report()
main()