# Video 6: FASTA files and Python (Code the Genome)

YouTube: https://www.youtube.com/@CodetheGenome

## Files
- genomes.fasta : 3 real genomes from NCBI (phiX174 phage, HIV-1, SARS-CoV-2)
- read_fasta.py : reads a FASTA file, prints name, length and GC percent

## Run
    python3 read_fasta.py genomes.fasta

Expected output:

    NC_001422.1 5386 44.8
    NC_001802.1 9181 42.1
    NC_045512.2 29903 38.0

## Cheat sheet
| Command | What it does |
| --- | --- |
| ls | list files in the folder |
| head genomes.fasta | show the first 10 lines |
| grep ">" genomes.fasta | show only the header lines |
| grep -c ">" genomes.fasta | count the sequences |
| wc -c genomes.fasta | count characters in the file |

## FASTA format
- A line starting with > is the header (name and description).
- The lines after it are the sequence. It can run over several lines.
- The next > starts a new sequence.

## Data source
Sequences downloaded from NCBI Nucleotide: NC_001422.1, NC_001802.1, NC_045512.2
