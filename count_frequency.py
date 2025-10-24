# Count the frequency of each word in a sentence

def word_frequency(sentence: str) -> dict:
    words = sentence.split()
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq


if __name__ == "__main__":
    sentence = "apple banana apple orange banana apple"
    result = word_frequency(sentence)
    print(result)