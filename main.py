import os
import re


def get_clean_words(text):
    return re.findall(r"\b[a-zA-Z]+(?:'[a-zA-Z]+)?\b", text.lower())


def count_specific_word(text, search_word):
    words = get_clean_words(text)
    target = search_word.strip().lower()

    count = 0
    index = 0
    while index < len(words):
        if words[index] == target:
            count += 1
        index += 1

    return count


def identify_most_common_word(text):
    words = get_clean_words(text)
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
    words = get_clean_words(text)
    if len(words) == 0:
        return 0.0
    else:
        total_characters = 0
        for word in words:
            total_characters += len(word)
        return total_characters / len(words)


def count_paragraphs(text):
    if not text or not text.strip():
        return 0
    else:
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
        return len(paragraphs)


def count_sentences(text):
    if not text or not text.strip():
        return 0
    else:
        cleaned_text = (
            text.replace("Inc.", "Inc")
            .replace("Dr.", "Dr")
            .replace("Mr.", "Mr")
            .replace("Mrs.", "Mrs")
            .replace("Ms.", "Ms")
        )
        sentences = [s.strip() for s in re.split(r"[.!?]+", cleaned_text) if s.strip()]
        return len(sentences)


if __name__ == "__main__":
    article_path = os.path.join(os.path.dirname(__file__), "article.txt")
    if os.path.exists(article_path):
        with open(article_path, "r", encoding="utf-8") as file:
            sample_text = file.read()

        print("Occurrences of 'pie':", count_specific_word(sample_text, "pie"))
        print("Most common word:", identify_most_common_word(sample_text))
        print("Average word length:", calculate_average_word_length(sample_text))
        print("Paragraphs:", count_paragraphs(sample_text))
        print("Sentences:", count_sentences(sample_text))