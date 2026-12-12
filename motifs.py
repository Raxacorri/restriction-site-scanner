import re

IUPAC_MAP = {
    "A": "A",
    "C": "C",
    "G": "G",
    "T": "T",
    "U": "T",
    "R": "[AG]",
    "Y": "[CT]",
    "S": "[GC]",
    "W": "[AT]",
    "K": "[GT]",
    "M": "[AC]",
    "B": "[CGT]",
    "D": "[AGT]",
    "H": "[ACT]",
    "V": "[ACG]",
    "N": "[ACGT]",
}


# Converts an IUPAC nucleotide motif string into a regular expression pattern.
def iupac_to_regex(motif):
    return "".join(IUPAC_MAP[base] for base in motif.upper())


# Finds all overlapping 1-based start positions of an IUPAC motif on a sequence.
def find_sites(seq, motif):
    pattern = iupac_to_regex(motif)
    lookahead_pattern = f"(?={pattern})"
    return [match.start() + 1 for match in re.finditer(lookahead_pattern, seq.upper())]


    if __name__ == "__main__":
    print("Test positions:", find_sites("GTCGACGTTAAC", "GTYRAC"))