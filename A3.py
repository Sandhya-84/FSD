text = input("Enter a string or sentence: ")
cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
is_palindrome = cleaned == cleaned[::-1]

words = text.split()
word_count = len(words)

vowels = "aeiouAEIOU"
vowel_count = sum(1 for ch in text if ch in vowels)

print("\nText Analysis ")
print(f"Original Text : {text}")
print(f"Palindrome    : {'Yes' if is_palindrome else 'No'}")
print(f"Word Count    : {word_count}")
print(f"Vowel Count   : {vowel_count}")