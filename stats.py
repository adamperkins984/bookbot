character_count = {}
def get_num_words(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    list_of_words = file_contents.split()
    number_of_words = len(list_of_words)
    print(f"Found {number_of_words} total words")

def get_num_characters(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    character_list = list(file_contents.lower())
    for character in character_list:
        if character in character_count:
            character_count[character] += 1
        else:
            character_count[character] = 1

def sort_on(items):
    return items["num"]
def pretty_report():
    dictionary_list = []
    for char in character_count:
        number = character_count[char]
        if char not in dictionary_list and char.isalpha():
            dictionary_list.append({"char": char, "num": number})
    dictionary_list.sort(reverse=True, key=sort_on)
    for entry in dictionary_list:
        print(f"{entry["char"]}: {entry["num"]}")