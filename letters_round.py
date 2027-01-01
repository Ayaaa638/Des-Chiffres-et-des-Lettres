import random

def vowel_or_consonant():
    vowels = ["a","e","i","o","u","y"]
    consonants = ["b","c","d","f","g","h","j","k","l","m","n","p","q","r","s","t","v","w","x","z"]
    random_letters = []
    while len(random_letters) < 10: 
        player_selection = input("Enter 'V' if you want a vowel or 'C' if you want a consonant:").upper()
        if player_selection == 'V':
            random_letters.append(random.choice(vowels)) 
        elif player_selection == 'C':
            random_letters.append(random.choice(consonants))
        else:
            raise ValueError("You can only enter 'V' or 'C'")
        print(len(random_letters)) 
    return random_letters   

def letter_count(random_letters):
    count = {}
    for letters in random_letters:
        if letters in count:
            count[letters] += 1
        else:
            count[letters] = 1
    return count


###-------- HELPER FUNCTIONS -----------
def can_build(word, counts):
    """Requirements B2
    Check if the word can be built from the random letters"""
    for letter in word:
        if letter not in counts: 
            return False
        elif letter in counts and word.count(letter) > counts[letter]:
            return False 
    return True

#B3
def longest_word_of_user(english_words, counts):
    word = input("Enter the longest english word you can make with the letters: ")
    if word in english_words and can_build(word, counts):
        print("You have entered a valid word.")
    else:
        raise ValueError("That word is not valid.")

    return word 

#B4
def fetch_words_from_english_dictionary(filename, word):
    with open(filename, 'r') as file:
        words = [line.strip().lower() for line in file]
    return words


def longest_english_word(english_words, counts):
    longest_word = ""
    for word in english_words:
        if len(word) <= len(counts):
            if can_build(word, counts) and len(word) > len(longest_word):
                longest_word = word

    return longest_word

#B5

def score(longest_word, word):
    L = len(longest_word)
    l = len(word)
    s = 100 - (L - l) * 10
    return s

def letters_round():
    try:
        random_letters = vowel_or_consonant()
        print(random_letters)
        count = letter_count(random_letters)
        print(count)
        fetched_words = fetch_words_from_english_dictionary("list_of_english_words.txt", random_letters)
        longest_word = longest_english_word(fetched_words, count)
        longest_user_word = longest_word_of_user(fetched_words, count)
        print(longest_user_word)
        s = score(longest_word, longest_user_word)
        print("This is your score:", s)
        print("This was the longest word that you could have built with the given letters:", longest_word)
    except ValueError as error:
        print(error)
