user_input = input("Enter a string: ")

# Convert to lowercase to make the check case-insensitive
text = user_input.lower()

# Check palindrome
if text == text[::-1]:
    print(f"'{user_input}' is a palindrome.")
else:
    print(f"'{user_input}' is not a palindrome.")
