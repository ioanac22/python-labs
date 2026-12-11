# Laborator 5 - Problema 1: word_frequency
# Numara de cate ori apare fiecare cuvant intr-un text.
# Ignora majusculele si semnele de punctuatie.
# Exemplu: "Ana si Maria au plecat la mare. Maria are rau de mare."
#       -> {'ana': 1, 'si': 1, 'maria': 2, ..., 'mare': 2, ...}


def clean_text(text):
    # Pastram doar literele, cifrele si cratima (pentru cuvinte ca "s-au").
    # Orice alt caracter (. , ! ? etc.) devine spatiu.
    cleaned = ""
    for ch in text.lower():
        if ch.isalnum() or ch == "-":
            cleaned = cleaned + ch
        else:
            cleaned = cleaned + " "
    return cleaned


def has_letter(word):
    for ch in word:
        if ch.isalpha():
            return True
    return False


def get_words(text):
    words = []
    for word in clean_text(text).split():
        word = word.strip("-")  # scoatem cratimele de la capete (ex: "-ana-")
        if has_letter(word):    # "123" sau "-" nu sunt cuvinte
            words.append(word)
    return words


def word_frequency(text):
    frequency = {}
    for word in get_words(text):
        if word in frequency:
            frequency[word] = frequency[word] + 1
        else:
            frequency[word] = 1
    return frequency


def read_text(message):
    # Cere un text care sa contina cel putin un cuvant
    while True:
        text = input(message).strip()

        if text == "":
            print("Nu ai introdus nimic. Incearca din nou.")
            continue

        if len(get_words(text)) == 0:
            print("Textul nu contine niciun cuvant (doar cifre sau simboluri). Incearca din nou.")
            continue

        return text


def ask_to_continue():
    while True:
        answer = input("Doresti sa continui? (y/n): ").strip().lower()
        if answer in ["da", "d", "y", "yes"]:
            return True
        if answer in ["nu", "n", "no"]:
            return False
        print("Raspunde doar cu 'y' sau 'n'.")


def main():
    print("Frecventa cuvintelor dintr-un text")

    while True:
        text = read_text("Introdu textul: ")
        frequency = word_frequency(text)

        print(f"Frecventa cuvintelor: {frequency}")
        print(f"Cuvinte diferite: {len(frequency)}")

        if not ask_to_continue():
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")