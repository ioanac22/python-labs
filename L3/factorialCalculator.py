# Laborator 3 - Exercitiul 2: FactorialCalculator
# Calculeaza factorialul unui numar: n! = 1 x 2 x 3 x ... x n (iar 0! = 1)

MAX_N = 1000  # peste aceasta valoare rezultatul are prea multe cifre de afisat


def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result = result * i
    return result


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
    print("Calculator factorial")

    while True:
        n = read_integer("Introdu un numar intreg: ")

        if n < 0:
            print("Factorialul nu exista pentru numere negative.")
            continue
        if n > MAX_N:
            print(f"Numarul este prea mare. Alege un numar pana la {MAX_N}.")
            continue

        print(f"{n}! = {factorial(n)}")

        if not ask_to_continue():
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")