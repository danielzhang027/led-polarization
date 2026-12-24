"""Compare three deep-UV LED lens interfaces using published efficiencies."""

import argparse
import csv
import sys
from dataclasses import dataclass
from typing import TextIO


@dataclass(frozen=True)
class Interface:
    """All inputs and results are fractions, not percentage points."""

    name: str
    te: float
    tm: float

    def __post_init__(self) -> None:
        if not (0 < self.te <= 1 and 0 < self.tm <= 1):
            raise ValueError("Each extraction efficiency must be in (0, 1].")

    def output(self, source_tm: float) -> tuple[float, float]:
        """Return (total extraction efficiency, TM share of the extracted light)."""
        if not 0 <= source_tm <= 1:
            raise ValueError("Source TM fraction must be between 0 and 1.")
        extracted_te = (1 - source_tm) * self.te
        extracted_tm = source_tm * self.tm
        total = extracted_te + extracted_tm
        return total, extracted_tm / total

    @property
    def parity(self) -> float:
        """Source TM fraction that makes the two extracted powers equal."""
        return self.te / (self.te + self.tm)


# Kang et al. (2025), Fig. 1, https://doi.org/10.37188/CJL.20240321
INTERFACES = (
    Interface("Air gap", 0.0396, 0.0049),
    Interface("Thick resin", 0.0720, 0.0135),
    Interface("Thin bond", 0.0924, 0.0197),
)


def write_sweep(stream: TextIO) -> None:
    """Sample every percentage point, inclusive, with fractions in the CSV."""
    rows = csv.writer(stream, lineterminator="\n")
    rows.writerow(("interface", "source_tm", "extraction", "output_tm"))
    for step in range(101):
        source_tm = step / 100
        for lens in INTERFACES:
            total, share = lens.output(source_tm)
            rows.writerow((lens.name, f"{source_tm:.2f}", f"{total:.6f}", f"{share:.8f}"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--tm", type=float, default=0.5,
                         help="source TM fraction from 0 to 1 (default 0.5)")
    options.add_argument("--sweep", action="store_true",
                         help="write the full 0 to 1 source sweep to standard output as CSV")
    args = parser.parse_args()
    if args.sweep:
        write_sweep(sys.stdout)
        return
    if not 0 <= args.tm <= 1:
        parser.error("--tm must be a fraction from 0 to 1, e.g. 0.50")

    print(f"TM share at source: {args.tm:.1%}")
    print(f"{'Interface':<15}{'Extraction':>12}{'TM in output':>16}{'TM for parity':>17}")
    for lens in INTERFACES:
        total, share = lens.output(args.tm)
        print(f"{lens.name:<15}{total:>12.3%}{share:>16.1%}{lens.parity:>17.1%}")


if __name__ == "__main__":
    main()
