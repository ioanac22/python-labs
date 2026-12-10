# Laborator 4 - Exercitiul 3: RemoveDuplicates
# Elimina duplicatele dintr-o lista de numere, pastrand ordinea primei aparitii.
# Exemplu: 1, 1, 2, 3, 4, 4, 5, 4 -> 1, 2, 3, 4, 5


class DuplicateRemover:
    def remove_duplicates(self, numbers):
        unique_numbers = []
        for number in numbers:
            if number not in unique_numbers:
                unique_numbers.append(number)
        return unique_numbers


def read_number_list(message):
    # Cere numere intregi separate prin virgula (ex: 1, 1, 2, 3)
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
                print(f"'{part}' nu este un numar intreg. Separa numerele prin virgula (ex: 1, 2, 3).")
                is_valid = False
                break

        if is_valid:
            return numbers


def ask_to_continue():
    while True:
        answer = input("Doresti sa continui? (y/n): ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Raspunde doar cu 'y' sau 'n'.")


def main():
    remover = DuplicateRemover()
    print("Eliminarea duplicatelor")

    while True:
        numbers = read_number_list("Introdu numere separate prin virgula: ")
        unique_numbers = remover.remove_duplicates(numbers)

        text = ", ".join(str(number) for number in unique_numbers)
        print(f"Rezultat: {text}")

        if not ask_to_continue():
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")
