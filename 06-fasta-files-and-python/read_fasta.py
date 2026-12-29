import sys

# Usage: python3 read_fasta.py genomes.fasta
filename = sys.argv[1]

sequences = {}
name = None
with open(filename) as f:
    for line in f:
        line = line.strip()
        if line.startswith(">"):
            name = line[1:].split()[0]
            sequences[name] = ""
        else:
            sequences[name] += line

for name, seq in sequences.items():
    gc = (seq.count("G") + seq.count("C")) / len(seq) * 100
    print(name, len(seq), round(gc, 1))
