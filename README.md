# Flash Cards

A command-line flash cards application built with Python.

## Description

This application allows users to create, manage, and quiz themselves with flash cards. Cards consist of terms and their definitions. The app tracks mistakes and can identify the hardest cards.

## Features

- **Add Card**: Add a new term and definition pair.
- **Remove Card**: Remove an existing card.
- **Import Cards**: Load cards from a file (format: term::definition::mistakes).
- **Export Cards**: Save cards to a file.
- **Ask**: Quiz yourself with random cards and track mistakes.
- **Log**: Save the session log to a file.
- **Hardest Card**: Find the card(s) with the most mistakes.
- **Reset Stats**: Reset mistake counts for all cards.

## Usage

Run the application with:

```bash
python main.py
```

Follow the on-screen prompts to perform actions.

### Command Line Arguments

- `--import_from=<file>`: Import cards from the specified file on startup.
- `--export_to=<file>`: Export cards to the specified file on exit.

## File Format

Cards are stored in text files with each line in the format:

```
term::definition::mistakes
```

Where `mistakes` is the number of times the card was answered incorrectly.

## Requirements

- Python 3.x

No external dependencies.
