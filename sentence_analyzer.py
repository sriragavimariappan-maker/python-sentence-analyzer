def count_words(sentence):
    return len(sentence.split())


def longest_word(sentence):
    return max(sentence.split(), key=len)


def reverse_sentence(sentence):
    return sentence[::-1]


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


sentence = input("Enter a sentence: ")
print("Word count:", count_words(sentence))
print("Longest word:", longest_word(sentence))
print("Reversed:", reverse_sentence(sentence))

num = int(input("Enter a number: "))
if is_prime(num):
    print(num, "is a prime number")
else:
    print(num, "is not a prime number")
