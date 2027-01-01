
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
random_letters = vowel_or_consonant()
print(random_letters)
print(letter_count(random_letters))

def longest_word():
