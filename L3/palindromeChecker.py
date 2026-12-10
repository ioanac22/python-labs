# Laborator 3 - Exercitiul 1: PalindromeChecker
# Verifica daca un cuvant este palindrom (se citeste la fel in ambele sensuri).


def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]


def read_word(message):
    while True:
        text = input(message).strip()

        if text == "":
            print("Nu ai introdus nimic. Incearca din nou.")
            continue

        if " " in text:
            print("Te rog sa introduci un singur cuvant, fara spatii.")
            continue

        return text


def ask_to_continue():
    while True:
        answer = input("Doresti sa continui? (y/n): ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Raspunde doar cu 'y' sau 'n'.")


def main():
    print("Verificare palindrom")

    while True:
        word = read_word("Introdu un cuvant: ")

        if is_palindrome(word):
            print(f"'{word}' este palindrom.")
        else:
            print(f"'{word}' nu este palindrom.")

        if not ask_to_continue():
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")