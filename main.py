"""Угадать русские слова по перемешанным буквам."""

import random

WORDS = ("планета", "карандаш", "снежинка", "пингвин", "ромашка")


def shuffle_word(word: str) -> str:
    letters = list(word)
    random.shuffle(letters)
    result = "".join(letters)
    # Даже после перемешивания слово иногда остаётся прежним.
    return result if result != word else word[1:] + word[0]


def main() -> None:
    score = 0
    print("Угадайте слово по буквам. На каждое слово две попытки. Выход — q.")
    for word in random.sample(WORDS, len(WORDS)):
        print(f"\nБуквы: {shuffle_word(word)}")
        for _ in range(2):
            answer = input("Ответ: ").strip().casefold()
            if answer == "q":
                return
            if answer == word:
                score += 1
                print("Верно!")
                break
            print("Пока мимо.")
        else:
            print(f"Ответ: {word}")
    print(f"\nРезультат: {score} из {len(WORDS)}.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nИгра завершена.")
