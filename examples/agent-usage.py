#!/usr/bin/env python3
"""
Example: Using lightpanda-proxy in AI agents and automation scripts.

This demonstrates how to programmatically start the proxy, fetch rendered pages,
and extract content for AI processing.
"""

import subprocess
import time
import urllib.request
from html.parser import HTMLParser


class TextExtractor(HTMLParser):
    """Simple HTML to text converter."""

    def __init__(self):
        super().__init__()
        self.text = []
        self.skip_tags = {'script', 'style', 'nav', 'footer', 'header'}
        self.current_tag = None

    def handle_starttag(self, tag, attrs):
        self.current_tag = tag

    def handle_endtag(self, tag):
        self.current_tag = None

    def handle_data(self, data):
        if self.current_tag not in self.skip_tags:
            text = data.strip()
            if text:
                self.text.append(text)

    def get_text(self):
        return '\n'.join(self.text)


def fetch_rendered_page(url: str, proxy_url: str = 'http://127.0.0.1:8080') -> str:
    """Fetch a JS-rendered page through the proxy."""
    # Use direct URL mode: http://proxy/https://target
    full_url = f"{proxy_url}/{url}"

    with urllib.request.urlopen(full_url, timeout=60) as response:
        return response.read().decode('utf-8')


def extract_text(html: str) -> str:
    """Extract readable text from HTML."""
    parser = TextExtractor()
    parser.feed(html)
    return parser.get_text()


def main():
    # Start the proxy server
    print("Starting lightpanda-proxy...")
    proxy = subprocess.Popen(
        ['python3', '../proxy.py', '--port', '8080'],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    # Wait for proxy to start
    time.sleep(2)

    try:
        # Example: Fetch a GitHub page (requires JS for some content)
        url = "https://github.com/lightpanda-io/browser"
        print(f"\nFetching: {url}")

        html = fetch_rendered_page(url)
        text = extract_text(html)

        # Show first 1000 characters of extracted text
        print("\n--- Extracted Content (first 1000 chars) ---")
        print(text[:1000])
        print("...")

        # Example: Multiple pages
        urls = [
            "https://news.ycombinator.com",
            "https://github.com/trending",
        ]

        print("\n--- Fetching multiple pages ---")
        for url in urls:
            try:
                html = fetch_rendered_page(url)
                text = extract_text(html)
                print(f"\n{url}:")
                print(f"  HTML size: {len(html)} bytes")
                print(f"  Text size: {len(text)} chars")
                print(f"  Preview: {text[:100]}...")
            except Exception as e:
                print(f"  Error: {e}")

    finally:
        # Clean up
        print("\nStopping proxy...")
        proxy.terminate()
        proxy.wait()


if __name__ == '__main__':
    main()
