# Laborator 2 - Exercitiul 3: NumberGuessing
# Programul alege un numar aleator intre 1 si 20.
# Utilizatorul are 5 incercari sa il ghiceasca.

import random


class NumberGuessingGame:
    def __init__(self):
        self.secret_number = random.randint(1, 20)
        self.attempts_left = 5

    def check_guess(self, guess):
        self.attempts_left = self.attempts_left - 1
        if guess > self.secret_number:
            return "Prea mare"
        elif guess < self.secret_number:
            return "Prea mic"
        else:
            return "Corect!"


def read_guess(message):
    # Cere un numar intreg intre 1 si 20
    while True:
        text = input(message).strip()

        if text == "":
            print("Nu ai introdus nimic. Incearca din nou.")
            continue

        try:
            guess = int(text)
        except ValueError:
            print("Te rog sa introduci un numar intreg.")
            continue

        if guess < 1 or guess > 20:
            print("Numarul trebuie sa fie intre 1 si 20.")
            continue

        return guess


def ask_to_continue():
    while True:
        answer = input("Vrei sa mai joci o data? (y/n): ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Raspunde doar cu 'y' sau 'n'.")


def play_game():
    game = NumberGuessingGame()
    previous_guesses = []
    print("Am ales un numar intre 1 si 20. Ai 5 incercari!")

    while game.attempts_left > 0:
        guess = read_guess(f"Ghiceste numarul ({game.attempts_left} incercari ramase): ")

        if guess in previous_guesses:
            print("Ai mai incercat acest numar. Alege altul.")
            continue
        previous_guesses.append(guess)

        result = game.check_guess(guess)
        print(result)

        if result == "Corect!":
            print("Felicitari, ai castigat!")
            return

    print(f"Ai pierdut! Numarul era {game.secret_number}.")


def main():
    print("Ghiceste numarul ")

    while True:
        play_game()

        if not ask_to_continue():
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")