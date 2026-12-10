# Laborator 1 - Exercitiul 1: TemperatureConversion
# Converteste grade Celsius in grade Fahrenheit.
# Formula: Fahrenheit = Celsius x 9/5 + 32

import math


class TemperatureConverter:
    def celsius_to_fahrenheit(self, celsius):
        return celsius * 9 / 5 + 32


def read_number(message):
    # Cere un numar pana cand utilizatorul introduce unul valid
    while True:
        text = input(message).strip()

        if text == "":
            print("Nu ai introdus nimic. Incearca din nou.")
            continue

        # acceptam si virgula ca separator zecimal (ex: 36,6)
        text = text.replace(",", ".")

        try:
            number = float(text)
        except ValueError:
            print("Te rog sa introduci un numar valid (ex: 25 sau 36.6).")
            continue

        if math.isnan(number) or math.isinf(number):
            print("Te rog sa introduci un numar valid (ex: 25 sau 36.6).")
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
    converter = TemperatureConverter()
    print("Conversie Celsius -> Fahrenheit")

    while True:
        celsius = read_number("Introdu temperatura in grade Celsius: ")

        if celsius < -273.15:
            print("Temperatura nu poate fi sub zero absolut (-273.15 C).")
            continue

        fahrenheit = converter.celsius_to_fahrenheit(celsius)
        print(f"{celsius} C = {fahrenheit:.2f} F")

        if not ask_to_continue():
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")
