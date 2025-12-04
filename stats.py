import sys

def get_word_count(text):
    words = text.split()
    num_words = len(words)
    return num_words

def count_characters(text):
    characters = text.lower()
    char_counts = {}
    for x in characters:
        if x in char_counts:
            char_counts[x] += 1
        else:
            char_counts[x] = 1
    return char_counts

def sort_on(items):
    return items["num"]

def report(char_counts):
    sorted_list = []
    for x in char_counts:
        sorted_list.append({"char": x, "num": char_counts[x]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list