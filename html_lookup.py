import sqlite3
from pathlib import Path
from bs4 import BeautifulSoup

DB_PATH = Path(__file__).parent / "dictionaries/jitendex/jitendex.db"

con = sqlite3.connect(DB_PATH)

def html_headword(html):
    soup = BeautifulSoup(html, "html.parser")
    el = soup.select_one(".headword")

    return el.get_text(strip=True) if el else None


def raw_lookup(key, depth=0):
    cur = con.cursor()
    cur.execute("SELECT paraphrase FROM mdx WHERE entry = ?", (key,))
    results = []
    for (body,) in cur.fetchall():
        body = body.strip()
        if body.startswith("@@@LINK="):
            if depth < 5:  # guard against redirect loops
                results += raw_lookup(body[len("@@@LINK="):], depth + 1)
        else:
            results.append(body)
    results.sort(key=lambda html: html_headword(html) != key)
    return results

# html = "\n".join(raw_lookup("猫"))
# print(html_headword("\n".join(raw_lookup("猫"))))
