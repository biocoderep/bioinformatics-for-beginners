import gzip
import sys

filename = sys.argv[1]
reads = 0

with gzip.open(filename, "rt") as f:
    while True:
        header = f.readline().strip()
        if not header:
            break
        seq = f.readline().strip()
        plus = f.readline()
        qual = f.readline().strip()
        reads += 1
        scores = [ord(c) - 33 for c in qual]
        mean_q = sum(scores) / len(scores)
        if reads <= 5:
            print(header.split()[0], len(seq), round(mean_q, 1))

print("reads:", reads)
