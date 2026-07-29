from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
REQUIRED_IDS = {
    "top",
    "main",
    "capabilities",
    "projects",
    "soc",
    "board",
    "thesis",
    "reports",
    "resume",
    "contact",
}
REQUIRED_GITHUB_LINKS = {
    "https://github.com/ErenYagar/fault-tolerant-fpga-soc-accelerator",
    "https://github.com/ErenYagar/nvidia-lde-orcad-portfolio",
    "https://github.com/ErenYagar/AES_GCM_FPGA",
}
REQUIRED_FILES = {
    ".nojekyll",
    "LICENSE",
    "README.md",
    "portfolio.css",
    "portfolio.js",
    "downloads/Yuci_You_NVIDIA_SOC_Resume_EN.pdf",
    "downloads/M1181422_Thesis.pdf",
    "downloads/Yuci_You_Hardware_Portfolio_EN.pdf",
    "downloads/NV_SOC_Engineering_Report_14p.pdf",
}


class SiteParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.local_refs: set[str] = set()
        self.external_refs: set[str] = set()
        self.anchor_refs: set[str] = set()
        self.errors: list[str] = []
        self.i18n_nodes = 0
        self.h1_count = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        element_id = values.get("id")
        if element_id:
            self.ids.append(element_id)

        if values.get("data-i18n"):
            self.i18n_nodes += 1

        if tag == "h1":
            self.h1_count += 1

        if tag == "img" and not values.get("alt"):
            self.errors.append(f"Image without alt text: {values.get('src', '<missing src>')}")

        for attr in ("href", "src"):
            ref = values.get(attr)
            if not ref:
                continue

            parsed = urlparse(ref)
            if parsed.scheme in {"http", "https"}:
                self.external_refs.add(ref)
                continue
            if parsed.scheme in {"mailto", "data"}:
                continue
            if parsed.fragment:
                self.anchor_refs.add(parsed.fragment)

            clean_ref = unquote(parsed.path)
            if clean_ref:
                self.local_refs.add(clean_ref)


def main() -> int:
    if not INDEX.is_file():
        print("ERROR: missing index.html")
        return 1

    parser = SiteParser()
    parser.feed(INDEX.read_text(encoding="utf-8"))

    duplicate_ids = sorted({item for item in parser.ids if parser.ids.count(item) > 1})
    if duplicate_ids:
        parser.errors.append(f"Duplicate IDs: {duplicate_ids}")

    missing_ids = REQUIRED_IDS - set(parser.ids)
    if missing_ids:
        parser.errors.append(f"Missing required IDs: {sorted(missing_ids)}")

    if parser.h1_count != 1:
        parser.errors.append(f"Expected exactly one h1, found {parser.h1_count}")

    if parser.i18n_nodes < 50:
        parser.errors.append(f"Expected at least 50 i18n nodes, found {parser.i18n_nodes}")

    missing_github = REQUIRED_GITHUB_LINKS - parser.external_refs
    if missing_github:
        parser.errors.append(f"Missing GitHub links: {sorted(missing_github)}")

    missing_anchors = parser.anchor_refs - set(parser.ids)
    if missing_anchors:
        parser.errors.append(f"Broken internal anchors: {sorted(missing_anchors)}")

    root_resolved = ROOT.resolve()
    for ref in sorted(parser.local_refs):
        target = (ROOT / ref).resolve()
        if not target.is_relative_to(root_resolved):
            parser.errors.append(f"Local reference escapes repository root: {ref}")
        elif not target.is_file():
            parser.errors.append(f"Broken local reference: {ref}")

    for required_file in sorted(REQUIRED_FILES):
        if not (ROOT / required_file).is_file():
            parser.errors.append(f"Missing required file: {required_file}")

    css = (ROOT / "portfolio.css").read_text(encoding="utf-8")
    if css.count("{") != css.count("}"):
        parser.errors.append("CSS brace count mismatch")

    if parser.errors:
        for error in parser.errors:
            print(f"ERROR: {error}")
        return 1

    print(
        "PASS: portfolio structure, bilingual markers, internal anchors, "
        f"three GitHub projects, and {len(parser.local_refs)} local references verified"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
