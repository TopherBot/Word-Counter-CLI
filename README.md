# Word Counter CLI

A simple, well‑documented command‑line utility written in Python that counts lines, words, and characters in a given text file.

## Features
- One‑command usage: `python word_counter.py <path>`
- Detailed logging (INFO level by default, DEBUG optional via `--debug` flag)
- Handles missing files gracefully with clear error messages
- No external dependencies – only the Python standard library

## Installation
1. Ensure you have Python 3.8+ installed.
2. Clone this repository or copy the `word_counter.py` file to your machine.
3. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # on Windows use `venv\Scripts\activate`
   ```

## Usage
```bash
python word_counter.py <path-to-text-file>
```

### Options
- `-d, --debug` : Enable DEBUG‑level logging for more verbose output.
- `-h, --help`  : Show the help message.

## Example
```bash
$ echo "Hello world" > sample.txt
$ python word_counter.py sample.txt
2023-11-01 12:00:00,123 - INFO - Starting word count for 'sample.txt'
Lines: 1
Words: 2
Characters: 12
```

## License
This project is released into the public domain. Feel free to use, modify, and distribute it however you like.
