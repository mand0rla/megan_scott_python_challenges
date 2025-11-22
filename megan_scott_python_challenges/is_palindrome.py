import re

def is_palindrome(text):
    cleaned = re.sub(r"\W", "", text).lower()
    return cleaned == cleaned[::-1]
           
print(is_palindrome("racecar"))
print(is_palindrome("hello"))
print(is_palindrome("A man, a plan, a canal -- Panama!"))