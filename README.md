# Hex to OKLCH Converter

A Python command-line tool that converts hexadecimal color codes to OKLCH format.

## About OKLCH

OKLCH is a perceptually uniform color model that makes it easier to work with colors in web development. Unlike traditional color models like RGB or HSL, OKLCH ensures that colors with the same lightness value appear equally bright to the human eye, making it ideal for creating accessible and harmonious color palettes.

## Features

- Validates hex color codes
- Handles hex codes with or without the `#` symbol
- Converts to OKLCH format with properly rounded values
- Interactive command-line interface
- Error handling with helpful messages

## Installation

1. Clone this repository
2. Install the required dependency:
```bash
pip install coloraide
```

## Usage

Run the program:
```bash
python3 hex_to_oklch.py
```

Enter a hex color code when prompted (e.g., `FF5733` or `#FF5733`)

Example output:
```
Hex Value [#FF5733] → OKLCH Value [oklch(0.68 0.21 33.7)]
```

## Requirements

- Python 3.x
- coloraide library

## What I Learned

- Input validation and error handling
- Working with external Python libraries
- Control flow with loops and conditionals
- Creating user-friendly error handling and validation