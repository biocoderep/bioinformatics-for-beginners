# Video 7: FASTQ reads and quality scores (Code the Genome)

YouTube: https://www.youtube.com/@CodetheGenome

## Files
- test_1.fastq.gz : 100 real reads (nf-core test data, run ERR5069949)
- fastq_basic.py : reads a FASTQ file, prints name, length and average quality of the first 5 reads

## Run
    python3 fastq_basic.py test_1.fastq.gz

Expected output:

    @ERR5069949.2151832 150 35.2
    @ERR5069949.576388 77 33.9
    @ERR5069949.501486 146 35.0
    @ERR5069949.1331889 132 34.6
    @ERR5069949.2161340 80 29.0
    reads: 100

## Terminal commands
    zcat test_1.fastq.gz | head -n 4     # first read
    zcat test_1.fastq.gz | wc -l         # 400 lines
    echo $(( 400 / 4 ))                  # 100 reads

## FASTQ format (4 lines per read)
1. @ and the read name
2. DNA sequence
3. + sign
4. quality: one character per letter, score = character code - 33
