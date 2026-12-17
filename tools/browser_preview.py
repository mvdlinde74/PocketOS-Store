"""Build the static, isolated Preview Lab from the pinned portable runner."""
import argparse
import base64
from pathlib import Path
from store import BEGIN, END, ROOT, load_template, portable

def b64(data):
    return base64.b64encode(data)

def inject(data, marker, value):
    if data.count(marker) != 1:
        raise ValueError(f"Missing/ambiguous marker {marker!r}")
    return data.replace(marker, b64(value))

def build(output):
    # Reuse the exact pinned portable HTML renderer and its binary-verification
    # path. Move its script to the worker, adapting host DOM/input only.
    runner = portable.render_template(load_template())
    script = runner.split(b"<script>", 1)[1].rsplit(b"</script>", 1)[0]
    start, body = script.split(BEGIN, 1)
    _, end = body.split(END, 1)
    prefix = (ROOT / "web/worker-host.js").read_bytes() + b"\n" + start + BEGIN
    suffix = END + end
    frame = (ROOT / "web/island.html").read_bytes()
    frame = inject(frame, b"__WORKER_PREFIX__", prefix)
    frame = inject(frame, b"__WORKER_SUFFIX__", suffix)
    page = (ROOT / "web/preview.html").read_bytes()
    page = inject(page, b"__ISLAND__", frame)
    page = inject(page, b"__SAMPLE__", (ROOT / "examples/lab-tap-grid/app.js").read_bytes())
    licenses = b"\n\n".join((ROOT/"vendor"/name).read_bytes() for name in
                            ("atum-LICENSE", "raith-LICENSE", "pocketos-LICENSE"))
    page = inject(page, b"__LICENSES__", licenses)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as f:
        f.write(page)

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,required=True)
    build(p.parse_args().output)
