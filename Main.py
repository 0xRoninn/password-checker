MIN_LENGTH=12

password = input("Enter your password: ")
score = 0

if len(password) >= MIN_LENGTH:
    score += 1
else:
    print("Password must be at least 12 characters long.")

has_uppercase = False
has_lowercase = False
has_digit = False
has_symbol = False

for ch in password:
    if ch.isupper():
        has_uppercase = True
    elif ch.islower():
        has_lowercase = True
    elif ch.isdigit():
        has_digit = True
    else:
        has_symbol = True

if has_uppercase:
    score += 1
else:
    print("Password must contain an uppercase letter.")

if has_lowercase:
    score += 1
else:
    print("Password must contain a lowercase letter.")

if has_digit:
    score += 1
else:
    print("Password must contain a digit.")

if has_symbol:
    score += 1
else:
    print("Password must contain a symbol.")

print(f"Score: {score}/5")
