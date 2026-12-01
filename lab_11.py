username = input("Enter your username: ")
password = input("Enter your password: ")

print("\n" + "=" * 40)
print("PASSWORD VALIDATION REPORT")
print("=" * 40)

print("Username:", username)
print("Password:", "*" * len(password))


if len(password) >= 8:
    print("[PASS] Minimum 8 characters")
    rule1 = True
else:
    print("[FAIL] Minimum 8 characters")
    rule1 = False

if any(char.isdigit() for char in password):
    print("[PASS] At least one digit")
    rule2 = True
else:
    print("[FAIL] At least one digit")
    rule2 = False


if any(char.isupper() for char in password):
    print("[PASS] At least one uppercase letter")
    rule3 = True
else:
    print("[FAIL] At least one uppercase letter")
    rule3 = False

print("\n--- Result ---")


if rule1 and rule2 and rule3:
    print("Password is VALID!")
    print("Account created successfully for", username + "!")
else:
    print("Password is INVALID.")

print("=" * 40)