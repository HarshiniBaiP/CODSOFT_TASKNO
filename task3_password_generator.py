"""CodSoft Task 3: Secure random password generator."""
import secrets
import string

def generate_password(length, use_lower=True, use_upper=True,
                      use_digits=True, use_symbols=True):
    groups = []
    if use_lower:
        groups.append(string.ascii_lowercase)
    if use_upper:
        groups.append(string.ascii_uppercase)
    if use_digits:
        groups.append(string.digits)
    if use_symbols:
        groups.append("!@#$%^&*()-_=+[]{};:,.?/")

    if not groups:
        raise ValueError("Select at least one character type.")
    if length < len(groups):
        raise ValueError(
            f"Length must be at least {len(groups)} for the selected character types."
        )

    # Include at least one character from every selected group.
    password_chars = [secrets.choice(group) for group in groups]
    all_chars = "".join(groups)
    password_chars.extend(secrets.choice(all_chars) for _ in range(length - len(groups)))

    # Securely shuffle the characters.
    for i in range(len(password_chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        password_chars[i], password_chars[j] = password_chars[j], password_chars[i]
    return "".join(password_chars)

def ask_yes_no(prompt, default=True):
    answer = input(prompt).strip().lower()
    if not answer:
        return default
    return answer in ("y", "yes")

def main():
    print("===== PASSWORD GENERATOR =====")
    try:
        length = int(input("Desired password length (minimum 4): "))
        if length < 4:
            print("Please choose a length of at least 4.")
            return

        lower = ask_yes_no("Include lowercase letters? (Y/n): ")
        upper = ask_yes_no("Include uppercase letters? (Y/n): ")
        digits = ask_yes_no("Include numbers? (Y/n): ")
        symbols = ask_yes_no("Include symbols? (Y/n): ")

        password = generate_password(length, lower, upper, digits, symbols)
        print(f"\nGenerated password: {password}")
        print("Store it safely; do not share it with anyone.")
    except ValueError as error:
        print(f"Error: {error}")

if __name__ == "__main__":
    main()
