# Laborator 3 - Exercitiul 3: DistanceBetweenPoints
# Calculeaza distanta euclidiana dintre doua puncte (x1, y1) si (x2, y2).
# Formula: d = radical((x2 - x1)^2 + (y2 - y1)^2)

import math

MAX_COORDINATE = 1000000000  # coordonate prea mari ar da eroare la ridicarea la patrat


def distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def read_number(message):
    while True:
        text = input(message).strip()

        if text == "":
            print("Nu ai introdus nimic. Incearca din nou.")
            continue

        text = text.replace(",", ".")

        try:
            number = float(text)
        except ValueError:
            print("Te rog sa introduci un numar valid (ex: 3 sau -2.5).")
            continue

        if math.isnan(number) or abs(number) > MAX_COORDINATE:
            print("Te rog sa introduci un numar valid, nu prea mare.")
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
    print("Distanta dintre doua puncte")

    while True:
        print("Primul punct:")
        x1 = read_number("  x1 = ")
        y1 = read_number("  y1 = ")
        print("Al doilea punct:")
        x2 = read_number("  x2 = ")
        y2 = read_number("  y2 = ")

        result = distance(x1, y1, x2, y2)
        print(f"Distanta dintre ({x1}, {y1}) si ({x2}, {y2}) este {result:.2f}")

        if not ask_to_continue():
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")
