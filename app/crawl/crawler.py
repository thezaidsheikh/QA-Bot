import time
import requests
from collections import deque, defaultdict
from urllib.parse import urlparse, urljoin
from app.utils.crawlingFilter import is_irrelevant, extract_links,extract_clean_text

# Fetching data from the url
def fetch_page(url: str) -> str:
    """
    Download a page and return its raw HTML as text.
    We send a User-Agent header so we don't look like some empty default bot.
    We also raise if the request failed.
    """
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text


def crawl(seed_urls):
    # Collect already seen links
    # to avoid visiting same pages
    seen = set()
    per_domain_count = defaultdict(int)
    queue = deque(seed_urls)
    results = []
    max_depth = 10

    while queue:
        url = queue.popleft()
        domain = urlparse(url).netloc

        if is_irrelevant(url):
            continue
        if url in seen:
            continue
        if per_domain_count[domain] >= max_depth:
            continue
        
        try:
            html = fetch_page(url)
        except Exception as e:
            print(f"skip {url} ({e})")
            continue

        seen.add(url)
        per_domain_count[domain] += 1

        title, links = extract_links(url, html)
        lines = extract_clean_text(html)
        results.append({"url": url, "title": title,"html":lines})

        # enqueue new links (same domain only, to keep it polite)
        for link in links:
            if urlparse(link).netloc == domain and link not in seen:
                queue.append(link)

        # Be nice about crawling speed
        # This is a bit naive though
        time.sleep(1)

    return results