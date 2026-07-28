from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
REQUIRED_IDS = {"main", "top", "soc", "board", "thesis", "resume"}
REQUIRED_DOWNLOADS = {
    "assets/docs/Yuci_You_Hardware_Portfolio_EN.pdf",
    "assets/docs/Yuci_You_Hardware_Portfolio_ZH.pdf",
    "assets/docs/Yuci_You_NVIDIA_SOC_Resume_EN.pdf",
    "assets/docs/Yuci_You_NVIDIA_SOC_Resume_ZH.pdf",
}


class SiteParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.local_refs: set[str] = set()
        self.downloads: set[str] = set()
        self.errors: list[str] = []
        self.bilingual_nodes = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        element_id = values.get("id")
        if element_id:
            self.ids.add(element_id)

        if values.get("data-zh") and values.get("data-en"):
            self.bilingual_nodes += 1

        if tag == "img" and not values.get("alt"):
            self.errors.append(f"Image without alt text: {values.get('src', '<missing src>')}")

        for attr in ("href", "src"):
            ref = values.get(attr)
            if not ref or ref.startswith(("#", "mailto:", "data:")):
                continue
            parsed = urlparse(ref)
            if parsed.scheme or parsed.netloc:
                continue
            clean_ref = parsed.path
            self.local_refs.add(clean_ref)
            if tag == "a" and "download" in values:
                self.downloads.add(clean_ref)


def main() -> int:
    parser = SiteParser()
    parser.feed(INDEX.read_text(encoding="utf-8"))

    missing_ids = REQUIRED_IDS - parser.ids
    if missing_ids:
        parser.errors.append(f"Missing required IDs: {sorted(missing_ids)}")

    if parser.bilingual_nodes < 20:
        parser.errors.append(f"Expected at least 20 bilingual nodes, found {parser.bilingual_nodes}")

    missing_downloads = REQUIRED_DOWNLOADS - parser.downloads
    if missing_downloads:
        parser.errors.append(f"Missing resume download links: {sorted(missing_downloads)}")

    for ref in sorted(parser.local_refs):
        if not (ROOT / ref).is_file():
            parser.errors.append(f"Broken local reference: {ref}")

    for required_file in ("styles.css", "script.js", "README.md", "LICENSE"):
        if not (ROOT / required_file).is_file():
            parser.errors.append(f"Missing required file: {required_file}")

    if parser.errors:
        for error in parser.errors:
            print(f"ERROR: {error}")
        return 1

    print(
        "PASS: site structure, bilingual content, accessibility basics, "
        f"and {len(parser.local_refs)} local references verified"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
