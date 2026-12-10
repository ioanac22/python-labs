# Laborator 2 - Exercitiul 2: MultiplesFinder
# Afiseaza toti multiplii lui x care sunt mai mici decat y.

MAX_MULTIPLES = 10000  # ca sa nu blocam programul cu prea multe numere


class MultiplesFinder:
    def find_multiples(self, x, y):
        multiples = []
        current = x
        while current < y:
            multiples.append(current)
            current = current + x
        return multiples


def read_integer(message):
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
        answer = input("Doresti sa continui? (y/n): ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Raspunde doar cu 'y' sau 'n'.")


def main():
    finder = MultiplesFinder()
    print("Multiplii lui x mai mici decat y")

    while True:
        x = read_integer("Introdu x: ")
        if x <= 0:
            # cu x = 0 sau negativ, bucla din find_multiples nu s-ar mai opri
            print("x trebuie sa fie un numar pozitiv (mai mare decat 0).")
            continue

        y = read_integer("Introdu y: ")
        if y // x > MAX_MULTIPLES:
            print(f"Ar fi peste {MAX_MULTIPLES} multipli de afisat. Alege un y mai mic.")
            continue

        multiples = finder.find_multiples(x, y)

        if len(multiples) == 0:
            print(f"Nu exista multipli ai lui {x} mai mici decat {y}.")
        else:
            text = ", ".join(str(m) for m in multiples)
            print(f"Multiplii lui {x} mai mici decat {y} sunt: {text}")

        if not ask_to_continue():
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")