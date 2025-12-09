from bs4 import BeautifulSoup
from urllib.parse import urlparse,urljoin
import re

SKIP_KEYWORDS = ("login", "signin", "signup", "register", "cart", "checkout", "account", "auth")
COOKIE_KEYWORDS = ("cookie", "consent", "gdpr", "banner", "subscribe", "footer")
STRUCTURAL_KEYWORDS = (
    "nav",
    "navbar",
    "navigation",
    "header",
    "footer",
    "sidebar",
    "menu",
    "breadcrumb",
    "breadcrumbs",
    "hero",
    "subscribe",
    "newsletter",
    "popup",
    "modal",
    "overlay",
    "cta",
    "copyright"
)

# Filter out irrelevant links
def is_irrelevant(url: str) -> bool:
    parsed_url = urlparse(url)
    path_segments = parsed_url.path.split('/')
    for segment in path_segments:
        if segment.lower() in SKIP_KEYWORDS:
            return True
    return False


# Extracting links from the url
def extract_links(base_url: str, html: str):
    """Return (title, absolute_url) for all <a> links on the page."""
    soup = BeautifulSoup(html, "html.parser")
    page_title = soup.title.get_text(strip=True) if soup.title else ""
    links = []

    for a in soup.select("a[href]"):
        href = a.get("href", "").strip()
        abs_url = urljoin(base_url, href)
        links.append(abs_url)

    return page_title, links


# Extract clean text from html
def extract_clean_text(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")

    # Drop structural + non-visible blocks
    for tag in soup(["script", "style", "noscript", "iframe", "svg",
                     "nav", "header", "footer", "form", "aside"]):
        tag.decompose()

    # Remove cookie / promo banners by id/class hints
    for el in soup.find_all(True):
        if el is None:
            continue
        attrs = getattr(el, "attrs", None) or {}
        class_list = attrs.get("class") or []
        if isinstance(class_list, (list, tuple)):
            classes = " ".join(class_list).lower()
        else:
            classes = str(class_list).lower()
        element_id = str(attrs.get("id", "")).lower()
        role = str(attrs.get("role", "")).lower()

        if any(key in classes or key in element_id for key in COOKIE_KEYWORDS):
            el.decompose()
            continue

        if any(
            key in classes or key in element_id or key in role
            for key in STRUCTURAL_KEYWORDS
        ):
            el.decompose()

    # Extract visible text
    raw_text = soup.get_text(separator="\n")

    # Normalize whitespace and drop noise
    lines = []
    for line in raw_text.splitlines():
        normalized = re.sub(r"\s+", " ", line).strip()
        if normalized:  # skip empties
            lines.append(normalized)

    return "\n".join(lines)


def chunk_by_sentences(text: str, sentences_per_chunk: int = 10) -> list[str]:
    """
    Split text into chunks by sentence count
    More natural boundaries than character splitting
    """
    # Simple sentence splitter (production would use NLTK or spaCy)
    sentences = text.replace('!', '.').replace('?', '.').split('.')
    sentences = [s.strip() for s in sentences if s.strip()]
    
    chunks = []
    for i in range(0, len(sentences), sentences_per_chunk):
        chunk = '. '.join(sentences[i:i + sentences_per_chunk]) + '.'
        chunks.append(chunk)
    
    return chunks

def create_string_from_chunks(chunks: list[str], text: str) -> str:
    """
    Extract a specific field from chunks and join them.
    For 'chunk_text', joins with newlines for readability.
    For 'parent_url', returns unique URLs separated by newlines.
    """
    if text == "parent_url":
        # Get unique URLs only - convert to list first to avoid generator exhaustion
        urls = [chunk.get(text, "") for chunk in chunks if chunk.get(text)]
        unique_urls = list(set(urls))
        return "\n".join(unique_urls)
    else:
        # For chunk_text, join with newlines - use list comprehension
        texts = [chunk.get(text, "") for chunk in chunks if chunk.get(text)]
        return "\n".join(texts)