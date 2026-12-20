
import re

def analyze_text(paragraph):

    print("\n========== TEXT ANALYSIS REPORT ==========")
    words = paragraph.split()
    sentences = re.split(r'[.!?]+', paragraph)
    sentences = [s for s in sentences if s.strip()]

    print("Total Words:", len(words))
    print("Total Sentences:", len(sentences))
    uppercase = 0
    lowercase = 0
    digits = 0
    special = 0
    spaces = 0

    for char in paragraph:
        if char.isupper():
            uppercase += 1
        elif char.islower():
            lowercase += 1
        elif char.isdigit():
            digits += 1
        elif char.isspace():
            spaces += 1
        else:
            special += 1

    print("\nCharacter Breakdown:")
    print("Uppercase:", uppercase)
    print("Lowercase:", lowercase)
    print("Digits:", digits)
    print("Special Symbols:", special)
    print("Spaces:", spaces)

    
    palindrome_words = []

    for word in words:
        clean_word = re.sub(r'[^a-zA-Z0-9]', '', word).lower()

        if len(clean_word) > 1 and clean_word == clean_word[::-1]:
            palindrome_words.append(word)

    print("\nPalindrome Words:", palindrome_words)

    reversed_words = [word[::-1] for word in words]

    print("Reversed Words:", reversed_words)

    masked_text = paragraph

    def mask_email(match):
        email = match.group()
        username, domain = email.split("@")
        masked_username = username[0] + "*" * max(0, len(username) - 1)
        return masked_username + "@" + domain

    masked_text = re.sub(
        r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
        mask_email,
        masked_text
    )

    def mask_phone(match):
        phone = match.group()
        digits_only = re.sub(r'\D', '', phone)
        return "*" * max(0, len(digits_only) - 4) + digits_only[-4:]

    masked_text = re.sub(
        r'(?<!\w)(?:\+91[\s-]?)?[6-9]\d{9}(?!\w)',
        mask_phone,
        masked_text
    )

    print("\nMasked Text Preview:")
    print(masked_text)


def check_password(password):

    print("\n========== PASSWORD SECURITY REPORT ==========")

    rules = {
        "Minimum 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase": (
            any(c.isupper() for c in password)
            and any(c.islower() for c in password)
        ),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a special symbol": any(
            not c.isalnum() and not c.isspace() for c in password
        ),
        "Contains no spaces": not any(c.isspace() for c in password)
    }

    score = 0

    for rule, passed in rules.items():
        if passed:
            score += 1
            print("[PASS]", rule)
        else:
            print("[FAIL]", rule)

    print("\nPassword Strength:", score, "/ 5")

    if score == 5:
        print("Strength: Strong")
    elif score >= 3:
        print("Strength: Moderate")
    else:
        print("Strength: Weak")


def main():

    print("TEXT FORENSICS & PASSWORD POLICY AUDITOR")

    paragraph = input("\nEnter a multi-word paragraph: ")

    password = input("Enter a candidate password: ")

    analyze_text(paragraph)
    check_password(password)


if __name__ == "__main__":
    main()
