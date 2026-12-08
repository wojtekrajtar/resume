"""Render the single-page HTML resume to PDF with WeasyPrint.

Usage: python tools/build_pdf.py <input.html> <output.pdf>
"""

import sys
from pathlib import Path

from weasyprint import HTML


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    target.parent.mkdir(parents=True, exist_ok=True)
    document = HTML(filename=str(source)).render()
    document.metadata.title = "Wojciech Rajtar – Technical Writer – Resume"
    document.metadata.authors = ["Wojciech Rajtar"]
    document.write_pdf(str(target))
    print(f"Wrote {target} ({len(document.pages)} pages)")


if __name__ == "__main__":
    main()
