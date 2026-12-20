from collections import Counter

words = {}
for message in range(16):
    word = ''.join(str((message // 8 + (message & x).bit_count()) % 2) for x in range(8))
    words[word] = f'{message:04b}'

print(Counter(word.count('1') for word in words))
for received in ['10111001', '10110001']:
    distances = {word: sum(a != b for a, b in zip(word, received)) for word in words}
    best = min(distances.values())
    for word, distance in distances.items():
        if distance == best:
            print(received, distance, word, words[word])
