# Laborator 5 - Problema 2: unique_pair_sum
# Gaseste perechile unice de numere din lista care adunate dau valoarea tinta.
# Fiecare pereche este un tuplu (a, b) cu a <= b.
# Exemplu: [1, 2, 3, 4, 3, 5, 6], tinta 7 -> {(1, 6), (2, 5), (3, 4)}

MAX_NUMBERS = 1000  # ca programul sa raspunda repede


def unique_pair_sum(numbers, target):
    pairs = set()  # set-ul pastreaza automat doar perechile unice

    # luam fiecare numar cu fiecare numar de DUPA el, ca sa nu folosim
    # acelasi element de doua ori
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                a = min(numbers[i], numbers[j])
                b = max(numbers[i], numbers[j])
                pairs.add((a, b))

    return pairs


def read_number_list(message):
    # Cere numere intregi separate prin virgula (ex: 1, 2, 3)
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

        if not is_valid:
            continue

        if len(numbers) < 2:
            print("Lista trebuie sa aiba cel putin 2 numere ca sa existe o pereche.")
            continue

        if len(numbers) > MAX_NUMBERS:
            print(f"Lista e prea lunga. Introdu cel mult {MAX_NUMBERS} numere.")
            continue

        return numbers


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


def format_pairs(pairs):
    # afisam perechile in ordine crescatoare, ca sa fie usor de citit
    sorted_pairs = sorted(pairs)
    return "{" + ", ".join(str(pair) for pair in sorted_pairs) + "}"


def ask_to_continue():
    while True:
        answer = input("Doresti sa continui? (y/n): ").strip().lower()
        if answer in ["da", "d", "y", "yes"]:
            return True
        if answer in ["nu", "n", "no"]:
            return False
        print("Raspunde doar cu 'da' sau 'nu'.")


def main():
    print("Perechi de numere cu suma data")

    while True:
        numbers = read_number_list("Introdu numere separate prin virgula: ")
        target = read_integer("Introdu valoarea tinta: ")

        pairs = unique_pair_sum(numbers, target)

        if len(pairs) == 0:
            print(f"Nu exista perechi care adunate sa dea {target}.")
        else:
            print(f"Perechile cu suma {target}: {format_pairs(pairs)}")

        if not ask_to_continue():
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")