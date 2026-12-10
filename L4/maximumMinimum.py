# Laborator 4 - Exercitiul 1: MaximumMinimum
# Citeste o lista de numere separate prin virgula si afiseaza maximul si minimul.


class ListAnalyzer:
    def find_maximum(self, numbers):
        return max(numbers)

    def find_minimum(self, numbers):
        return min(numbers)


def read_number_list(message):
    # Cere numere intregi separate prin virgula (ex: 3, 7, -2)
    while True:
        text = input(message).strip()

        if text == "":
            print("Nu ai introdus nimic. Incearca din nou.")
            continue

        parts = text.split(",")
        numbers = []
        is_valid = True

        for part in parts:
            part = part.strip()

            if part == "":
                print("Lista are un element gol (doua virgule la rand sau virgula la final).")
                is_valid = False
                break

            try:
                numbers.append(int(part))
            except ValueError:
                print(f"'{part}' nu este un numar intreg. Separa numerele prin virgula (ex: 3, 7, -2).")
                is_valid = False
                break

        if is_valid:
            return numbers


def ask_to_continue():
    while True:
        answer = input("Doresti sa continui? (d/n): ").strip().lower()
        if answer == "d":
            return True
        if answer == "n":
            return False
        print("Raspunde doar cu 'y' sau 'n'.")


def main():
    analyzer = ListAnalyzer()
    print("Maximul si minimul dintr-o lista")

    while True:
        numbers = read_number_list("Introdu numere separate prin virgula: ")

        print(f"Lista: {numbers}")
        print(f"Maximul este: {analyzer.find_maximum(numbers)}")
        print(f"Minimul este: {analyzer.find_minimum(numbers)}")

        if not ask_to_continue():
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")
