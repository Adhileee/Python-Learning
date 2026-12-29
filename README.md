# Daily Utility Toolkit 🧰

A beginner-friendly Python command-line app containing practical everyday tools.

## Features

- **Smart calculator:** addition, subtraction, multiplication, division, modulo and powers.
- **Percentage tools:** calculate a percentage, discount price and GST-inclusive price.
- **Expense tracker:** save expenses to a local CSV file and view a running total.
- **Working-hours calculator:** calculate shift duration, including overnight shifts and unpaid breaks.
- **Unit converter:** kilometres/miles, kilograms/pounds, Celsius/Fahrenheit and centimetres/inches.
- **Date calculator:** find days between dates or calculate a date in the past/future.

## Requirements

- Python 3.9 or newer
- No third-party packages required

## Run

Open a terminal in this folder and run:

```bash
python main.py
```

On some Windows installations, use:

```bash
py main.py
```

## Data and privacy

The expense tracker stores entries in `expenses.csv` in this folder. The file is created when the first expense is added. Keep personal financial information private; do not commit sensitive expense records to a public repository.

## Project structure

```text
daily-utility-toolkit/
├── main.py
├── calculator.py
├── percentage.py
├── expense_tracker.py
├── time_calculator.py
├── unit_converter.py
├── date_calculator.py
└── README.md
```

## Learning goals

This project practices Python functions, modules, loops, conditionals, exception handling, dates, and CSV file operations.
