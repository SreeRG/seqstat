import io
from seqstat.cli import n50, read_fasta, read_fastq, summarize


def test_n50():
    assert n50([2, 2, 2, 3, 3, 4, 8, 8]) == 8


def test_fasta():
    handle = io.StringIO(">a\nACGT\nAC\n>b\nGGGG\n")
    stats = summarize(read_fasta(handle))
    assert stats["records"] == 2
    assert stats["total_bases"] == 10
    assert stats["max_len"] == 6


def test_fastq():
    handle = io.StringIO("@r1\nACGT\n+\nIIII\n@r2\nGGCC\n+\n!!!!\n")
    stats = summarize(read_fastq(handle))
    assert stats["gc_percent"] == 75.0
    assert stats["mean_quality"] == 20.0
