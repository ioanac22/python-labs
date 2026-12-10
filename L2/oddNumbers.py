# Laborator 2 - Exercitiu suplimentar
# Citeste un numar n si afiseaza toate numerele impare pana la n.
# Exemplu: n = 10 -> 1, 3, 5, 7, 9

MAX_N = 100000  # ca sa nu blocam programul cu prea multe numere

class OddNumbers:
    def get_odd_numbers(self, n):
        odd_numbers = []
        for i in range(1, n + 1):
            if i % 2 != 0:
                odd_numbers.append(i)
        return odd_numbers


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
    odd = OddNumbers()
    print("Numerele impare pana la n")

    while True:
        n = read_integer("Introdu n: ")

        if n < 1:
            print("n trebuie sa fie cel putin 1.")
            continue
        if n > MAX_N:
            print(f"n este prea mare. Alege un numar pana la {MAX_N}.")
            continue

        numbers = odd.get_odd_numbers(n)
        text = ", ".join(str(number) for number in numbers)
        print(f"Rezultat: {text}")

        if not ask_to_continue():
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")
