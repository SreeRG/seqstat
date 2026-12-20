"""seqstat: quick stats for FASTA/FASTQ files (plain or .gz)."""
import argparse
import gzip
import json


def open_file(path):
    return gzip.open(path, "rt") if path.endswith(".gz") else open(path)


def read_fasta(handle):
    seq = []
    for line in handle:
        line = line.strip()
        if line.startswith(">"):
            if seq:
                yield "".join(seq), None
            seq = []
        elif line:
            seq.append(line)
    if seq:
        yield "".join(seq), None


def read_fastq(handle):
    while True:
        header = handle.readline()
        if not header:
            return
        seq = handle.readline().strip()
        handle.readline()  # '+' line
        qual = handle.readline().strip()
        yield seq, qual


def n50(lengths):
    total = sum(lengths)
    running = 0
    for length in sorted(lengths, reverse=True):
        running += length
        if running >= total / 2:
            return length
    return 0


def summarize(records):
    lengths = []
    gc = qsum = qn = 0
    for seq, qual in records:
        lengths.append(len(seq))
        s = seq.upper()
        gc += s.count("G") + s.count("C")
        if qual:
            qsum += sum(ord(c) - 33 for c in qual)
            qn += len(qual)
    total = sum(lengths)
    if not lengths or total == 0:
        return {"records": len(lengths), "total_bases": 0}
    out = {
        "records": len(lengths),
        "total_bases": total,
        "min_len": min(lengths),
        "mean_len": round(total / len(lengths), 1),
        "max_len": max(lengths),
        "n50": n50(lengths),
        "gc_percent": round(100 * gc / total, 2),
    }
    if qn:
        out["mean_quality"] = round(qsum / qn, 2)
    return out


def stats_for_file(path):
    with open_file(path) as handle:
        first = handle.read(1)
        handle.seek(0)
        if first == ">":
            return summarize(read_fasta(handle))
        if first == "@":
            return summarize(read_fastq(handle))
        raise ValueError(f"{path}: not FASTA or FASTQ")


def main():
    parser = argparse.ArgumentParser(description="Quick stats for FASTA/FASTQ files.")
    parser.add_argument("files", nargs="+", help="FASTA/FASTQ files (.gz supported)")
    parser.add_argument("--json", action="store_true", help="output JSON")
    args = parser.parse_args()

    results = {f: stats_for_file(f) for f in args.files}
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for f, stats in results.items():
            print(f"== {f}")
            for key, value in stats.items():
                print(f"{key:>14}: {value}")


if __name__ == "__main__":
    main()
