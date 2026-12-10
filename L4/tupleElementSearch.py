# Laborator 4 - Exercitiul 2: TupleElementSearch
# Creeaza o tupla din valori separate prin virgula si cauta o valoare in ea.
# Exemplu: input: 1, 2 | cauta: 2 | output: 2 se regaseste in tupla la indexul 1.


class TupleSearcher:
    def find_index(self, values, value):
        # returneaza indexul valorii sau -1 daca nu exista in tupla
        if value in values:
            return values.index(value)
        return -1


def convert_value(text):
    # transformam "2" in numarul 2; restul raman text (ex: "mar")
    try:
        return int(text)
    except ValueError:
        return text


def read_tuple(message):
    while True:
        text = input(message).strip()

        if text == "":
            print("Nu ai introdus nimic. Incearca din nou.")
            continue

        parts = text.split(",")
        values = []
        is_valid = True

        for part in parts:
            part = part.strip()
            if part == "":
                print("Lista are un element gol (doua virgule la rand sau virgula la final).")
                is_valid = False
                break
            values.append(convert_value(part))

        if is_valid:
            return tuple(values)


def read_value(message):
    while True:
        text = input(message).strip()

        if text == "":
            print("Nu ai introdus nimic. Incearca din nou.")
            continue

        return convert_value(text)


def ask_to_continue():
    while True:
        answer = input("Doresti sa continui? (y/n): ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Raspunde doar cu 'y' sau 'n'.")


def main():
    searcher = TupleSearcher()
    print("Cautare intr-o tupla")

    while True:
        values = read_tuple("Introdu valori separate prin virgula: ")
        print(f"Tupla: {values}")

        value = read_value("Ce valoare cauti? ")
        index = searcher.find_index(values, value)

        if index == -1:
            print(f"{value} nu se regaseste in tupla.")
        else:
            print(f"{value} se regaseste in tupla la indexul {index}.")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")