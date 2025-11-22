def caesar_cipher(text, shift):
    result = ""

    for char in text:
        if char.isupper():

            shifted = ord(char) - ord('A')
            shifted = (shifted + shift) % 26
            result += chr (shifted + ord ('A'))
    
        elif char.islower():
            shifted = ord(char) - ord('a')
            shifted = (shifted + shift) % 26
            result += chr(shifted + ord('a'))

        else:
            result +=char

    return result

print(caesar_cipher("What's up, Buttercup?", 9))