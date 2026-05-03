# EC2 Random Name Generator

A Python script that generates unique, department-prefixed names for AWS EC2 instances. Built for shared AWS environments where Marketing, Accounting, and FinOps teams all spin up servers in the same account and need clear "license plates" so team members can tell who owns what.

## What it does

- Asks the user for their department.
- Validates that the department is one of: Marketing, Accounting, or FinOps (case-insensitive — `Accounting`, `accounting`, and `ACCOUNTING` all work).
- If the department isn't allowed, prints a friendly rejection message and exits.
- If allowed, asks how many EC2 names the user needs.
- Generates that many unique names in the format `Department-XXXXXX`, where `XXXXXX` is 6 random uppercase letters and digits.

## Example

What is your department? Marketing
How many EC2 names do you need? 3
Here are your 3 unique EC2 names:
Marketing-A7K2QM
Marketing-9XQMBT
Marketing-B3PLRD

## How to run

```bash
python3 gen_rand_ec2.py
```

## Requirements

- Python 3.6 or higher (uses f-strings)
- No external libraries needed — uses only the built-in `random` and `string` modules

## How it's structured

- **Imports** — `random` and `string` for the suffix generation
- **Constants** — `ALLOWED_DEPARTMENTS` list and `NAME_LENGTH` for easy configuration
- **Functions** — `is_valid_department`, `generate_random_suffix`, and `build_ec2_name`, each doing one job
- **Main logic** — guarded by `if __name__ == "__main__":`, validates input first, then loops to generate the requested number of names

## What I learned building this

- Defining functions with parameters and how values flow through nested function calls
- Using `random.choices()` and `string.ascii_uppercase + string.digits` to build a custom random pool
- Writing case-insensitive validation with `.lower()` and the `in` operator
- Structuring a Python file cleanly: imports → constants → functions → main logic
