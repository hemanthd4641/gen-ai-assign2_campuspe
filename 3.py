# String Manipulator Program
# This program performs different string operations on a user-entered sentence.

try:
    # Taking input from user
    sentence = input("Enter a sentence: ").strip()

    # Checking if input is empty
    if not sentence:
        raise ValueError("Sentence cannot be empty.")

    print("\nResults:")

    # 1. Original sentence
    print("Original:", sentence)

    # 2. Total characters (with spaces)
    characters_with_spaces = len(sentence)
    print("Characters (with spaces):", characters_with_spaces)

    # 3. Total characters (without spaces)
    characters_without_spaces = len(sentence.replace(" ", ""))
    print("Characters (without spaces):", characters_without_spaces)

    # 4. Total words
    words_list = sentence.split()
    total_words = len(words_list)
    print("Words:", total_words)

    # 5. Uppercase
    print("UPPERCASE:", sentence.upper())

    # 6. Lowercase
    print("lowercase:", sentence.lower())

    # 7. Title Case
    print("Title Case:", sentence.title())

    # 8. First word
    print("First word:", words_list[0])

    # 9. Last word
    print("Last word:", words_list[-1])

    # 10. Reversed sentence
    print("Reversed:", sentence[::-1])

except ValueError as error:
    print("Invalid input!", error)

except Exception:
    print("Something went wrong. Please try again.")