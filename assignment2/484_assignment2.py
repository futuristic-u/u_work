# State of the Union Speech Analyzer
# ---------------------------------------------------------------
# This program reads a State of the Union speech from a text file
# and displays the following information in tables:
#   - Word count
#   - Character count
#   - Average word length
#   - Average sentence length
#   - Word frequency distribution
#   - Top ten longest words
# Variable names match the pseudocode.
# ---------------------------------------------------------------

import re                          # re: regular expressions, used to find words and sentences
from collections import Counter    # Counter: counts how many times each word appears

# ---------- STARTING VALUES (match the pseudocode) ----------
filename = "state_of_union.txt"       # name of the speech file (same folder as this program)
top_words_limit = 10                  # how many of the most frequent words to show
longest_words_limit = 10              # how many of the longest words to show


def read_speech(filename):
    """Read the whole speech from a text file and return it as one string."""
    # "with" closes the file automatically when we are done reading it
    # encoding="utf-8" makes sure special characters are read correctly
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()


def get_words(speech_text):
    """Return a list of words found in the text."""
    # The pattern matches letters and numbers, and keeps an apostrophe
    # or hyphen when it sits inside a word (for example: don't, well-known)
    # Punctuation such as commas and periods is ignored
    return re.findall(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*", speech_text)


def get_sentences(speech_text):
    """Return a list of sentences found in the text."""
    # Split the text wherever a period, question mark, or exclamation mark appears
    pieces = re.split(r"[.!?]+", speech_text)
    # Remove extra spaces and throw away any empty pieces
    return [piece.strip() for piece in pieces if piece.strip()]


def print_table(title, headers, rows):
    """Print a simple text table with aligned columns."""
    # Step 1: find the width of each column (the longest item in that column)
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(str(cell)))

    # Step 2: build the horizontal line that separates the rows
    line = "+" + "+".join("-" * (w + 2) for w in widths) + "+"

    # Step 3: print the title, header row, and data rows
    # ljust() pads each item with spaces so the columns line up
    print()
    print(title)
    print(line)
    print("| " + " | ".join(h.ljust(widths[i]) for i, h in enumerate(headers)) + " |")
    print(line)
    for row in rows:
        print("| " + " | ".join(str(c).ljust(widths[i]) for i, c in enumerate(row)) + " |")
    print(line)


def main():
    """Run the analysis and display all of the tables."""
    # ---------- READ THE SPEECH FROM THE FILE ----------
    speech_text = read_speech(filename)

    # ---------- BREAK THE TEXT INTO WORDS AND SENTENCES ----------
    words = get_words(speech_text)
    sentences = get_sentences(speech_text)

    # ---------- CALCULATE BASIC STATISTICS ----------
    word_count = len(words)                                      # total number of words
    char_count = len(speech_text)                                # all characters, including spaces
    char_count_no_spaces = len("".join(speech_text.split()))     # characters without any spaces
    avg_word_length = sum(len(w) for w in words) / word_count    # total letters / number of words
    avg_sentence_length = word_count / len(sentences)            # words per sentence

    print_table(
        "SPEECH STATISTICS",
        ["Measure", "Value"],
        [
            ["Word count", f"{word_count:,}"],
            ["Character count (with spaces)", f"{char_count:,}"],
            ["Character count (no spaces)", f"{char_count_no_spaces:,}"],
            ["Average word length", f"{avg_word_length:.2f} characters"],
            ["Average sentence length", f"{avg_sentence_length:.2f} words"],
        ],
    )

    # ---------- COUNT HOW OFTEN EACH WORD APPEARS ----------
    # Convert words to lowercase so "The" and "the" are counted together
    word_frequency = Counter(w.lower() for w in words)

    freq_rows = []
    # most_common() returns the words with the highest counts first
    for word, count in word_frequency.most_common(top_words_limit):
        percent = count / word_count * 100     # share of all words in the speech
        freq_rows.append([word, count, f"{percent:.2f}%"])

    print_table(
        f"WORD FREQUENCY (TOP {top_words_limit})",
        ["Word", "Count", "Percent"],
        freq_rows,
    )

    # ---------- FIND THE LONGEST WORDS ----------
    # Use a set so each word is only listed once
    unique_words = set(w.lower() for w in words)

    # Sort by length (longest first); words with the same length go in A-Z order
    longest_words = sorted(unique_words, key=lambda w: (-len(w), w))[:longest_words_limit]

    # Number the words 1, 2, 3... and record the length of each
    longest_rows = [[rank, word, len(word)] for rank, word in enumerate(longest_words, 1)]

    print_table(
        f"TOP {longest_words_limit} LONGEST WORDS",
        ["Rank", "Word", "Length"],
        longest_rows,
    )


# Start the program
main()
