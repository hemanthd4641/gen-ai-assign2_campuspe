# Text Analysis Program
# This program performs multiple text analysis operations using functions.

# Function 1: Count Words
def count_words(text):
    words = text.split()
    return len(words)

# Function 2: Count Vowels
def count_vowels(text):
    vowels = "aeiou"
    return sum(1 for char in text.lower() if char in vowels)

# Function 3: Count Consonants
def count_consonants(text):
    vowels = "aeiou"
    return sum(1 for char in text.lower()
               if char.isalpha() and char not in vowels)

# Function 4: Reverse Text
def reverse_text(text):
    return text[::-1]

# Function 5: Check Palindrome
def is_palindrome(text):
    processed_text = text.replace(" ", "").lower()
    return processed_text == processed_text[::-1]

# Function 6: Remove Vowels
def remove_vowels(text):
    vowels = "aeiouAEIOU"
    return "".join(char for char in text if char not in vowels)

# Function 7: Word Frequency
def word_frequency(text):
    words = text.lower().split()
    frequency_dict = {}

    for word in words:
        frequency_dict[word] = frequency_dict.get(word, 0) + 1

    return frequency_dict

# Function 8: Longest Word
def longest_word(text):
    words = text.split()
    if not words:
        return ""
    return max(words, key=len)

# Function 9: Analyze Text
def analyze_text(text):
    print("\n=== TEXT ANALYSIS ===")

    print("Words:", count_words(text))
    print("Vowels:", count_vowels(text))
    print("Consonants:", count_consonants(text))
    print("Reversed:", reverse_text(text))
    print("Palindrome:", "Yes" if is_palindrome(text) else "No")
    print("Without vowels:", remove_vowels(text))

    longest = longest_word(text)
    if longest:
        print(f"Longest word: {longest} ({len(longest)} letters)")
    else:
        print("Longest word: None")

    frequency = word_frequency(text)
    print("Word Frequency:", ", ".join(f"{word}: {count}" for word, count in frequency.items()))


# Main Program
try:
    user_text = input("Enter text: ").strip()

    if not user_text:
        raise ValueError("Text cannot be empty.")

    analyze_text(user_text)

except ValueError as error:
    print("Invalid input!", error)

except Exception:
    print("Something went wrong. Please try again.")