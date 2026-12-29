# Video 8: Mini project, quality check and filter reads (Code the Genome)

YouTube: https://www.youtube.com/@CodetheGenome

## Files
- test_1.fastq.gz : 100 real reads (nf-core test data, run ERR5069949)
- fastq_qc.py : prints a quality report and keeps reads with average quality 30 or more

## Run
    python3 fastq_qc.py test_1.fastq.gz clean.fastq

Expected output:

    total reads: 100
    average length: 139.0
    average quality: 33.2
    reads with mean quality 30 or more: 86
    percent kept: 86.0

Try a different cutoff: change 30 in the script (25 keeps 100 reads, 35 keeps 30).
