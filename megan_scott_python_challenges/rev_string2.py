def reverse_string(maxim):
    reversed_maxim = ""
    for i in maxim:
        reversed_maxim = i + reversed_maxim
    return reversed_maxim
print (reverse_string("down the rabbit hole"))