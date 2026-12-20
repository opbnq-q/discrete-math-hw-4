def syndrome(word):
    result = 0
    for i, bit in enumerate(word[:71], 1):
        if bit == '1':
            result ^= i
    return result


def flip(word, position):
    i = position - 1
    return word[:i] + str(1 - int(word[i])) + word[i + 1:]


def show(word):
    print(*[word[i:i + 8] for i in range(0, len(word), 8)])


short = '0110111'
print(syndrome(short), flip(short, syndrome(short)))
bits = iter(f'{0x4E49434520545259:064b}'[::-1])
sent = ''.join(next(bits) if i & (i - 1) else '0' for i in range(1, 72))
checks = syndrome(sent)
for position in [1, 2, 4, 8, 16, 32, 64]:
    if checks & position:
        sent = flip(sent, position)
sent += str(sent.count('1') % 2)
show(sent)

first = '111000111010010001000001010100000001001010001011000010100100100011100101'
second = '111000111010010001000001010101000001001010001011000010100100100011100101'
for word in [first, second]:
    error = syndrome(word)
    parity = word.count('1') % 2
    print(error, parity)
    corrected = flip(word, error)
    show(corrected)
    print(sum(a != b for a, b in zip(sent, corrected)))
    if parity:
        data = ''.join(bit for i, bit in enumerate(corrected[:71], 1) if i & (i - 1))
        print(int(data[::-1], 2).to_bytes(8, 'big').decode())
