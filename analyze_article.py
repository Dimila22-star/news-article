import re


def extract_words(text):
    return re.findall(r"\b[a-zA-Z]+(?:'[a-zA-Z]+)?\b", text)


def count_specific_word(text, search_word):
    words = extract_words(text)
    target = search_word.strip().lower()

    count = 0
    for word in words:
        if word == target:
            count += 1
    return count


def identify_most_common_word(text):
    words = extract_words(text)
    if not words:
        return ""

    word_counts = {}
    for word in words:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1

    most_common = ""
    highest_count = 0
    for word, count in word_counts.items():
        if count > highest_count:
            most_common = word
            highest_count = count

    return most_common


def calculate_average_word_length(text):
    words = extract_words(text)
    if len(words) == 0:
        return 0.0
    else:
        total_characters = 0
        for word in words:
            total_characters += len(word)
        return total_characters / len(words)


def count_paragraphs(text):
    if not text.strip():
        return 0
    else:
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
        return len(paragraphs)


def count_sentences(text):
    if not text.strip():
        return 0
    else:
        sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
        return len(sentences)


def main():
    with open("article.txt", "r", encoding="utf-8") as file:
        article_text = file.read()

    most_common = identify_most_common_word(article_text)
    avg_word_length = calculate_average_word_length(article_text)
    paragraph_count = count_paragraphs(article_text)
    sentence_count = count_sentences(article_text)

    print("--- News Article Analysis ---")
    print(f"Most common word: '{most_common}'")
    print(f"Average word length: {avg_word_length:.2f} characters")
    print(f"Number of paragraphs: {paragraph_count}")
    print(f"Number of sentences: {sentence_count}")

    while True:
        user_word = input("\nEnter a word to count (or type 'quit' to exit): ").strip()
        if user_word.lower() == "quit":
            print("Exiting analysis.")
            break
        elif user_word == "":
            print("Please enter a valid word.")
        else:
            occurrences = count_specific_word(article_text, user_word)
            print(f"The word '{user_word}' appears {occurrences} time(s) in the article.")


if __name__ == "__main__":
    main()