sentence = input("Enter a sentence: ")
words = len(sentence.split())
vowels = 0
consonants = 0
digits = 0
spaces = 0
special = 0

for ch in sentence:

    if ch.lower() in "aeiou":
        vowels += 1

    elif ch.isalpha():
        consonants += 1

    elif ch.isdigit():
        digits += 1

    elif ch == " ":
        spaces += 1

    else:
        special += 1

total_characters = len(sentence)
total_letters = vowels + consonants
if total_letters > 0:
    percentage = (vowels / total_letters) * 100
else:
    percentage = 0

print("\n" + "=" * 40)
print("DOCUMENT ANALYSIS REPORT")
print("=" * 40)
print("Sentence:", sentence)
print("Total characters:", total_characters)
print("\n--- Character Breakdown ---")
print("Words:", words)
print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Spaces:", spaces)
print("Special characters:", special)
print("\n--- Summary ---")
print("Total letters:", total_letters)
print("Vowel percentage:", round(percentage, 1), "%")
print("\n" + "=" * 40)
print("Analysis Complete!")
print("=" * 40)