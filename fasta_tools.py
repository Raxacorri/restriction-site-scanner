import re

def read_fasta(filepath):
    sequences = {}
    current_name = None
    chunks = []

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if current_name is not None:
                    sequences[current_name] = "".join(chunks).upper()
                current_name = line[1:].split()[0]
                chunks = []
            else:
                chunks.append(line)

        if current_name is not None:
            sequences[current_name] = "".join(chunks).upper()

    return sequences
