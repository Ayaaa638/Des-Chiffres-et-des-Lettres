import numbers_round as nr 
import letters_round as lr

def main():
    print("Welcome to the game of Des Chiffres et des Lettres!")
    print("You will have two rounds: a numbers round and a letters round.")
    print("Let's start with the numbers round.")

    try:
        nr.numbers_round()
        print("Now, let's move on to the letters round.")
        lr.letters_round()
    except ValueError as error:
        print(error)    
    print("Thank you for playing Des Chiffres et des Lettres.")


if __name__ == "__main__":
    main()

#A FAIRE : faire afficher les phrases au debut, rajouter tt les strings, faire les bonus, BIEN RELIRE LES CONSIGNES, vérifier que tout marche 
