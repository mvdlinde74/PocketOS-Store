"""Render the single-fetch draft contract from canonical archival sources."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def render():
    template = (ROOT / "tools/vanilla_protocol.template.txt").read_bytes()
    spark = (ROOT / "SPARK.txt").read_bytes()
    founder = (ROOT / "FOUNDER_MESSAGE.txt").read_bytes()
    license_text = (ROOT / "LICENSE").read_bytes()
    header = b"```\n" + spark + b"```\n\n---\n\n" + founder + b"\n---\n\n"
    return template.replace(b"@@SPARK_HEADER@@", header).replace(b"@@LICENSE@@", license_text)

if __name__ == "__main__":
    (ROOT / "llms.txt").write_bytes(render())
