import gzip
import sys

infile = sys.argv[1]
outfile = sys.argv[2]

total = 0
kept = 0
lengths = []
mean_qualities = []

with gzip.open(infile, "rt") as f, open(outfile, "w") as out:
    while True:
        header = f.readline().strip()
        if not header:
            break
        seq = f.readline().strip()
        plus = f.readline().strip()
        qual = f.readline().strip()
        total += 1
        scores = [ord(c) - 33 for c in qual]
        mean_q = sum(scores) / len(scores)
        lengths.append(len(seq))
        mean_qualities.append(mean_q)
        if mean_q >= 30:
            kept += 1
            out.write(header + "\n" + seq + "\n" + plus + "\n" + qual + "\n")

print("total reads:", total)
print("average length:", round(sum(lengths) / total, 1))
print("average quality:", round(sum(mean_qualities) / total, 1))
print("reads with mean quality 30 or more:", kept)
print("percent kept:", round(kept / total * 100, 1))
