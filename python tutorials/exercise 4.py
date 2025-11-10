#Write a python program to translate a message into secret code language . Use the rules below 
#to translate normal English into secret code language

#Coding:
#if the word contains atleast 3 characters , remove the first  letter and append it all the end
#now append three random characters at the starting and the end
#else:
#simply reverse the string


#Decoding:
#if the word cointains less than 3 characters, reverse it
#else:
# remove 3 random characters from start and end.  Now remove the last letter and append it to the beginning
#Your program should ask whether you want to code or decode
word = str(input("Enter the word"))
'''if "code":
    print("code")
else:
    print("decode")'''
if len(word) >= 3:
    c = word[2:6] + word[1]
    print(c)
else:
    d = word[::-1]
    print(d)  
word2=str(input("Enter the word2"))
if len(word2) < 3:
    c1 = word2[::-1]
    print(c1)
else:

    import random
    import string

    def add_random_chars(word2):
       """
        Appends three random characters to the beginning and end of a string.

        Args:
           original_string (str): The input string.

        Returns:
           str: The modified string with random characters added.
       """
    # Define the set of characters to choose from
       characters = string.ascii_letters + string.digits + string.punctuation

    # Generate three random characters for the prefix
       prefix = ''.join(random.choice(characters) for _ in range(3))

    # Generate three random characters for the suffix
       suffix = ''.join(random.choice(characters) for _ in range(3))

    # Concatenate the prefix, original string, and suffix
       new_string = prefix + word2 + suffix
       return new_string

# Example usage:
    my_string = word2
    modified_string = add_random_chars(my_string)
    print(f"Original string: {my_string}")
    print(f"Modified string: {modified_string}")