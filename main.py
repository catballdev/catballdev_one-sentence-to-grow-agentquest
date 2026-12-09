"""Copy this script's contest sentence into the selected output folder."""

from pathlib import Path
import os


def write_entry(source: Path, output_dir: Path) -> None:
    """Copy the source bytes verbatim and leave the result readable by everyone."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_bytes(source.read_bytes())
    target.chmod(0o644)


# Find the entry beside this script even when launched from another folder.
script_dir = Path(__file__).resolve().parent
source = script_dir / "line.txt"
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
write_entry(source, output_dir)
