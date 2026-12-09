text = input("")
def is_palindrome(text):
    if text.lower(text[0]) == text.lower(text[-1]):
        return True
    else:
        return False
print(is_palindrome(text))