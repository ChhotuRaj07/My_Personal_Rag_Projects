#file No 1 
from pypdf import PdfReader
from bs4 import BeautifulSoup
from pathlib import Path
import re


def read_pdf(path: Path) -> str:
    text = []

    reader = PdfReader(str(path))

    for page in reader.pages:
        text.append(page.extract_text() or "")

    return "\n".join(text)


def read_md(path: Path) -> str:
    return path.read_text(
        encoding="utf-8",
        errors="ignore"
    )


def read_html(path: Path) -> str:
    soup = BeautifulSoup(
        path.read_text("utf-8", "ignore"),
        "html.parser"
    )

    for tag in soup(["script", "style", "nav", "footer"]):
        tag.decompose()

    return re.sub(
        r"\s+",
        " ",
        soup.get_text(" ", strip=True)
    )


def collect(root="vault"):
    docs = []

    for p in Path(root).rglob("*"):

        if p.suffix.lower() == ".pdf":
            docs.append((str(p), read_pdf(p)))

        elif p.suffix.lower() in {".md", ".txt"}:
            docs.append((str(p), read_md(p)))

        elif p.suffix.lower() in {".html", ".htm"}:
            docs.append((str(p), read_html(p)))

    return docs

