# Laborator 2 - Exercitiul 1: GradingSystem
# Transforma un scor procentual (0-100) intr-o nota de la A la F.

import math

class GradingSystem:
    def get_grade(self, score):
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"


def read_score(message):
    # Cere un scor intre 0 si 100
    while True:
        text = input(message).strip()

        if text == "":
            print("Nu ai introdus nimic. Incearca din nou.")
            continue

        text = text.replace(",", ".")

        try:
            score = float(text)
        except ValueError:
            print("Te rog sa introduci un numar (ex: 85).")
            continue

        if math.isnan(score) or score < 0 or score > 100:
            print("Scorul trebuie sa fie intre 0 si 100.")
            continue

        return score


def ask_to_continue():
    while True:
        answer = input("Doresti sa continui? (y/n): ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Raspunde doar cu 'y' sau 'n'.")


def main():
    grading = GradingSystem()
    print("Sistem de notare")

    while True:
        score = read_score("Introdu scorul procentual (0-100): ")
        grade = grading.get_grade(score)
        print(f"Pentru scorul {score} nota este {grade}.")

        if not ask_to_continue():
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")