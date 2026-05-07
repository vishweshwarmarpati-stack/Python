ch = input("Enter a character: ")

if ch.isalpha():
    if ch.lower() in ['a','e','i','o','u']:
        print(ch, "is a Vowel")
    else:
        print(ch, "is a Consonant")
else:
    print(ch, "is a Special Character") 