import random
import string
import math

# -------------------------------
# PASSWORD GENERATOR
# -------------------------------
def generate_password(length=12, use_digits=True, use_symbols=True):
    characters = string.ascii_letters

    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    password = ''.join(random.choice(characters) for _ in range(length))
    return password


# -------------------------------
# PASSWORD STRENGTH CHECKER
# -------------------------------
def check_strength(password):
    length = len(password)

    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    score = sum([has_lower, has_upper, has_digit, has_symbol])

    # Entropy calculation
    pool_size = 0
    if has_lower:
        pool_size += 26
    if has_upper:
        pool_size += 26
    if has_digit:
        pool_size += 10
    if has_symbol:
        pool_size += 32

    entropy = length * math.log2(pool_size) if pool_size else 0

    # Strength classification
    if length < 8 or score < 2:
        strength = "Weak"
    elif length >= 8 and score >= 3:
        strength = "Strong"
    else:
        strength = "Medium"

    return strength, entropy


# -------------------------------
# MAIN PROGRAM
# -------------------------------
def main():
    print("===== Password Tool =====")

    while True:
        print("\n1. Generate Password")
        print("2. Check Password Strength")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            try:
                length = int(input("Enter password length: "))
                pwd = generate_password(length)
                print("Generated Password:", pwd)
            except:
                print("Invalid input!")

        elif choice == "2":
            pwd = input("Enter password to check: ")
            strength, entropy = check_strength(pwd)
            print(f"Strength: {strength}")
            print(f"Entropy: {entropy:.2f} bits")

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()