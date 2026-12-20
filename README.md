# seqstat

A small command-line tool for quick summary statistics of FASTA and FASTQ files. Plain and gzip-compressed (`.gz`) files are both supported, and the format is detected automatically.

## Features

- Number of records and total bases
- Minimum, mean and maximum sequence length
- N50
- GC content (%)
- Mean base quality (FASTQ only)
- Human-readable or JSON output
- Multiple input files in one run

## Installation

Requires Python 3.9 or newer.

```bash
git clone https://github.com/SreeRG/seqstat.git
cd seqstat
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Usage

```bash
seqstat reads.fastq.gz
seqstat assembly.fasta
seqstat sample1.fastq sample2.fastq --json
```

### Example

```
$ seqstat test.fasta
== test.fasta
       records: 2
   total_bases: 22
       min_len: 10
      mean_len: 11.0
       max_len: 12
           n50: 12
    gc_percent: 59.09
```

```
$ seqstat test.fastq
== test.fastq
       records: 2
   total_bases: 16
       min_len: 8
      mean_len: 8.0
       max_len: 8
           n50: 8
    gc_percent: 75.0
  mean_quality: 20.0
```

### Options

| Option | Description |
|---|---|
| `files` | One or more FASTA/FASTQ files (`.gz` supported) |
| `--json` | Print results as JSON |

## Running the tests

```bash
pip install pytest
pytest
```

## Project structure

```
seqstat/
├── pyproject.toml
├── seqstat/
│   ├── __init__.py
│   └── cli.py
└── tests/
    └── test_seqstat.py
```

## Notes

- Quality scores are assumed to be Phred+33 encoded (standard Illumina).
- FASTQ files are expected to use four lines per record.

## Roadmap

- [ ] Read-length histogram
- [ ] Paired-end support
- [ ] GitHub Actions for automated tests
- [ ] PyPI release

## License

MIT
