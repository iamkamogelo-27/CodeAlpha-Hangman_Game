# CodeAlpha Hangman

A simple text-based Hangman game written in Python for my CodeAlpha Python Programming Internship (Task 1).

## How it works
- The computer picks a random word from 5 words and shows a clue for it
- You guess one letter at a time
- Correct letters appear in the word
- The letters you have already guessed are listed
- You lose after 6 wrong guesses and win by finding every letter
- After each round you can play again with a new word or quit

## How to run
```
python hangman.py
```

## Example
```
Welcome to Hangman!

Clue: A popular programming language
Word: _ _ _ _ _ _
Guess a letter: o
Good guess!

Clue: A popular programming language
Word: _ _ _ _ o _
Guessed: o
Guess a letter: z
Wrong! Guesses left: 5
```

## Concepts used
Dictionaries (word and clue), lists, strings and string methods (`lower`, `strip`, `join`), `sorted`, the `random` module, `while` loops with `break` (including a loop inside a loop), `for` loops and `if / elif / else`.
