"""Refresh the news block in README.md from the public RSS feed."""
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

FEED = "https://www.machineidentitysecurity.com/api/rss?lang=en"
START, END = "<!-- NEWS:START -->", "<!-- NEWS:END -->"
LIMIT = 5


def render(xml_text: str) -> str:
    items = ET.fromstring(xml_text).findall("./channel/item")[:LIMIT]
    lines = []
    for it in items:
        title = " ".join((it.findtext("title") or "").split()).replace("[", "(").replace("]", ")")
        link = (it.findtext("link") or "").strip()
        if not title or not link.startswith("https://www.machineidentitysecurity.com/"):
            continue  # only trust links back to our own site
        date = parsedate_to_datetime(it.findtext("pubDate")).strftime("%Y-%m-%d") if it.findtext("pubDate") else ""
        lines.append(f"- `{date}` [{title}]({link})")
    return "\n".join(lines)


def splice(readme: str, block: str) -> str:
    pattern = re.compile(re.escape(START) + ".*?" + re.escape(END), re.S)
    assert pattern.search(readme), "news markers missing in README.md"
    return pattern.sub(lambda _: f"{START}\n{block}\n{END}", readme)


def main() -> int:
    req = urllib.request.Request(FEED, headers={"User-Agent": "profile-readme-news"})
    with urllib.request.urlopen(req, timeout=30) as r:
        block = render(r.read(2_000_000).decode("utf-8"))  # stdlib expat skips external entities; cap size anyway
    if not block:
        print("feed returned no usable items, README left untouched")
        return 0
    with open("README.md", encoding="utf-8") as f:
        old = f.read()
    new = splice(old, block)
    if new != old:
        with open("README.md", "w", encoding="utf-8") as f:
            f.write(new)
    print("updated" if new != old else "no change")
    return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        sample = ('<rss><channel><item><title>A [b]</title><link>https://www.machineidentitysecurity.com/n/1</link>'
                  '<pubDate>Fri, 11 Dec 2026 12:00:00 GMT</pubDate></item>'
                  '<item><title>evil</title><link>https://evil.example/x</link></item></channel></rss>')
        out = render(sample)
        assert out == "- `2026-12-11` [A (b)](https://www.machineidentitysecurity.com/n/1)", out
        assert splice(f"x\n{START}\nold\n{END}\ny", out) == f"x\n{START}\n{out}\n{END}\ny"
        print("self-test ok")
        sys.exit(0)
    sys.exit(main())
