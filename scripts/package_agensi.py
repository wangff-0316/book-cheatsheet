"""Build a minimal Agensi ZIP from the repository; standard library only."""
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "SKILL.md", "LICENSE",
    "references/extraction.md", "references/compression.md",
    "references/data-format.md", "references/layout.md", "references/quality.md",
    "assets/schema.json", "examples/demo-source.md", "examples/demo.json",
    "examples/demo-source.en.md", "examples/demo.en.json",
    "scripts/validate.py", "scripts/render.py", "scripts/render_essential.py", "scripts/render_unified.py",
    "references/essential.md", "examples/essential.demo.json",
)

def standalone_renderer():
    validator = (ROOT / "scripts/validate.py").read_text(encoding="utf-8")
    renderer = (ROOT / "scripts/render.py").read_text(encoding="utf-8")
    css = (ROOT / "assets/style.css").read_text(encoding="utf-8")
    header = "from validate import validate\nROOT=Path(__file__).resolve().parent.parent"
    css_read = "(ROOT/'assets/style.css').read_text(encoding='utf-8')"
    if "\ndef main():" not in validator or header not in renderer or css_read not in renderer:
        raise ValueError("Renderer/validator layout changed; update the packager.")
    combined = renderer.replace(header, validator.split("\ndef main():", 1)[0] +
                                "\nEMBEDDED_CSS = " + repr(css), 1)
    combined = combined.replace(css_read, "EMBEDDED_CSS", 1)
    compile(combined, "scripts/render.py", "exec")
    return combined.encode("utf-8")

def build(output):
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    parts = skill.split("---", 2)
    if len(parts) != 3 or parts[0].strip() or not all(
        any(line.startswith(key + ":") and line.partition(":")[2].strip()
            for line in parts[1].splitlines()) for key in ("name", "description")
    ):
        raise ValueError("SKILL.md must have name and description frontmatter.")
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for name in FILES:
            data = standalone_renderer() if name == "scripts/render.py" else (ROOT / name).read_bytes()
            info = ZipInfo(name, date_time=(2020, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    return output

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "dist/book-cheatsheet-agensi.zip")
    args = parser.parse_args()
    print(build(args.out))

if __name__ == "__main__":
    main()
