from bs4 import BeautifulSoup
from urllib.parse import urlparse,urljoin
import re

SKIP_KEYWORDS = ("login", "signin", "signup", "register", "cart", "checkout", "account", "auth")
COOKIE_KEYWORDS = ("cookie", "consent", "gdpr", "banner", "subscribe")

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
        classes = " ".join(el.get("class", [])).lower()
        element_id = (el.get("id") or "").lower()
        if any(key in classes or key in element_id for key in COOKIE_KEYWORDS):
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