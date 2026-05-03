
# 1. IMPORTS =======

import random   # for picking random characters
import string   # for the letter and digit "Scrabble tiles"

# 2. CONSTANTS =======

ALLOWED_DEPARTMENTS = ["marketing", "accounting", "finops"]
NAME_LENGTH = 6   # how many random characters at the end of each name

# 4. FUNCTIONS =======

def is_valid_department(department):
    """Return True if the department is one of the allowed ones."""
    return department.lower() in ALLOWED_DEPARTMENTS

def generate_random_suffix(length):
    """Return a random string like 'A7K2' of the given length."""
    pool = string.ascii_uppercase + string.digits
    return ''.join(random.choices(pool, k=length))

def build_ec2_name(department, length):
    """Combine department + random suffix into one name."""
    suffix = generate_random_suffix(length)
    return f"{department}-{suffix}"

# 5. MAIN LOGIC =======

if __name__ == "__main__":
    
    department = input("What is your department? ")

    if not is_valid_department(department):
        print("Sorry, this Name Generator is only for Marketing, Accounting and FinOps.")
    else: 
        quantity = int(input("How many EC2 names do you need? "))
        print(f"\nHere are your {quantity} unique EC2 names:") 
        for i in range(quantity):
            name = build_ec2_name(department, NAME_LENGTH)
            print(name)