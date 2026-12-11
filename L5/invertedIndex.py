# Laborator 5 - Problema 3: inverted_index
# Pentru fiecare cuvant, retine in ce documente apare (indicii documentelor).
# Exemplu:
#   ["pisica a stat pe covor", "cainele a stat in ceata"]
#   -> {'pisica': {0}, 'a': {0, 1}, 'stat': {0, 1}, ...}

MAX_DOCUMENTS = 20

def clean_text(text):
    # Pastram literele, cifrele si cratima (ca "s-au" sa ramana un cuvant).
    # Semnele de punctuatie devin spatii.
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
        word = word.strip("-")
        if has_letter(word):
            words.append(word)
    return words


def inverted_index(documents):
    index = {}
    for i in range(len(documents)):
        for word in get_words(documents[i]):
            if word not in index:
                index[word] = set()
            index[word].add(i)
    return index


def read_integer_in_range(message, minimum, maximum):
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

        if number < minimum or number > maximum:
            print(f"Numarul trebuie sa fie intre {minimum} si {maximum}.")
            continue

        return number


def read_document(message):
    # Cere un document care sa contina cel putin un cuvant
    while True:
        text = input(message).strip()

        if text == "":
            print("Documentul nu poate fi gol. Incearca din nou.")
            continue

        if len(get_words(text)) == 0:
            print("Documentul nu contine niciun cuvant (doar cifre sau simboluri). Incearca din nou.")
            continue

        return text


def read_documents():
    count = read_integer_in_range(f"Cate documente vrei sa introduci? (1-{MAX_DOCUMENTS}): ", 1, MAX_DOCUMENTS)
    documents = []
    for i in range(count):
        documents.append(read_document(f"Documentul {i}: "))
    return documents


def print_index(index):
    print("Indexul inversat:")
    print("{")
    for word in index:
        print(f"  '{word}': {index[word]},")
    print("}")


def ask_to_continue():
    while True:
        answer = input("Doresti sa continui? (y/n): ").strip().lower()
        if answer in ["da", "d", "y", "yes"]:
            return True
        if answer in ["nu", "n", "no"]:
            return False
        print("Raspunde doar cu 'y' sau 'n'.")


def main():
    print("Index inversat")
    print("Documentele sunt numerotate de la 0, ca indicii dintr-o lista.")

    while True:
        documents = read_documents()
        index = inverted_index(documents)
        print_index(index)

        if not ask_to_continue():
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgramul a fost oprit.")