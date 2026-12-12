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


def validate_sequences(sequences):
    invalid_names = []
    for name, seq in sequences.items():
        if not re.fullmatch(r"[ACGT]+", seq):
            print(f"Warning: '{name}' contains characters other than ACGT.")
            invalid_names.append(name)
    return invalid_names


if __name__ == "__main__":
    sample = {"SEQ1": "ACGTACGT", "SEQ2": "ACGTNACGT"}
    print("Invalid sequences:", validate_sequences(sample))
