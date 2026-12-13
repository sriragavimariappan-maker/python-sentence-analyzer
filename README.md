# python-sentence-analyzer
# python-sentence-analyzer

A small beginner program that runs in the terminal. It takes a sentence and
reports some details about it, then takes a number and tells you whether it
is prime.

## Features

- Counts the words in a sentence
- Finds the longest word
- Reverses the sentence
- Checks whether a number is prime
- Prints every result with a label

## Requirements

- Python 3
- No extra libraries

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

        python-sentence-analyzer.py

   On Windows, use `python-sentence-analyzer.py`.

4. Type a sentence and press Enter.
5. Type a whole number and press Enter.

## Output

    Enter a sentence: I love Python
    Word count: 3
    Longest word: Python
    Reversed: nohtyP evol I
    Enter a number: 7
    7 is a prime number

## Functions

| Function | What it does |
|---|---|
| `count_words` | Splits the sentence at spaces and counts the parts |
| `longest_word` | Returns the word with the most characters |
| `reverse_sentence` | Reverses the sentence using slicing `[::-1]` |
| `is_prime` | Tries dividing the number by 2 up to n-1 |

## Decisions

- The sentence is reversed character by character, not word by word.
- Punctuation attached to a word counts as part of that word.
- If two words are equally long, the first one is shown.
- Numbers less than 2 are not prime.

## Limitations

- An empty sentence causes an error.
- Entering text or a decimal instead of a whole number causes an error.
- The prime check is slow for very large numbers.

## Possible improvements

- Ask again when the input is invalid.
- Ignore punctuation when finding words.
- Check divisors only up to the square root of the number.
