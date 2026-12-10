# Laborator 1 - Exercitiul 2: oddOrEven
# Verifica daca un numar intreg este par sau impar, folosind operatorul %.


class NumberChecker:
    def is_even(self, number):
        return number % 2 == 0


def read_integer(message):
    # Cere un numar intreg pana cand utilizatorul introduce unul valid
    while True:
        text = input(message).strip()

        if text == "":
            print("Nu ai introdus nimic. Incearca din nou.")
            continue

        try:
            number = int(text)
        except ValueError:
            print("Te rog sa introduci un numar intreg (fara litere si fara zecimale).")
            continue

        return number


def ask_to_continue():
    while True:
        answer = input("Doresti sa continui? (y/N): ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Raspunde doar cu 'y' sau 'n'.")


def main():
    checker = NumberChecker()
    print("Numar par sau impar")

    while True:
        number = read_integer("Introdu un numar intreg: ")

        if checker.is_even(number):
            print(f"Numarul {number} este par.")
        else:
            print(f"Numarul {number} este impar.")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")
