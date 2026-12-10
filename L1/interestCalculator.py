# Laborator 1 - Exercitiul 3: InterestCalculator
# Calculeaza dobanda simpla.
# Formula: Interest = (Principal x Rate x Time) / 100

import math

class InterestCalculator:
    def calculate_interest(self, principal, rate, time):
        return (principal * rate * time) / 100


def read_positive_number(message, allow_zero):
    # Cere un numar pozitiv
    while True:
        text = input(message).strip()

        if text == "":
            print("Nu ai introdus nimic. Incearca din nou.")
            continue

        text = text.replace(",", ".")

        try:
            number = float(text)
        except ValueError:
            print("Te rog sa introduci un numar valid (ex: 1000 sau 5.5).")
            continue

        if math.isnan(number) or math.isinf(number):
            print("Te rog sa introduci un numar valid (ex: 1000 sau 5.5).")
            continue

        if number < 0:
            print("Valoarea nu poate fi negativa.")
            continue

        if number == 0 and not allow_zero:
            print("Valoarea trebuie sa fie mai mare decat 0.")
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
    calculator = InterestCalculator()
    print("Calculator de dobanda")

    while True:
        principal = read_positive_number("Introdu principalul (suma initiala): ", False)
        rate = read_positive_number("Introdu rata anuala a dobanzii (ex: 5, 6, 10): ", True)
        time = read_positive_number("Introdu timpul in ani: ", False)

        interest = calculator.calculate_interest(principal, rate, time)
        print(f"Dobanda este: {interest:.2f}")
        print(f"Suma totala (principal + dobanda): {principal + interest:.2f}")

        if not ask_to_continue():
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")
