import random
import string

def generate_short_code(length=6):
    """Generates a random string of alphanumeric characters of a given length."""
    # Combine lowercase letters, uppercase letters, and digits (a-z, A-Z, 0-9)
    characters = string.ascii_letters + string.digits
    
    # Randomly select 'length' characters from the pool
    short_code = ''.join(random.choices(characters, k=length))
    
    return short_code

# Testing the function
if __name__ == '__main__':
    print("--- Generating 5 Sample Short Codes ---")
    for i in range(1, 6):
        code = generate_short_code()
        print(f"Code {i}: {code}")