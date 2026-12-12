from motifs import find_sites

COMPLEMENT_MAP = {
    "A": "T",
    "T": "A",
    "C": "G",
    "G": "C",
    "N": "N",
}


# Returns the reverse complement of a DNA sequence.
def reverse_complement(seq):
    return "".join(COMPLEMENT_MAP.get(base, base) for base in reversed(seq.upper()))
