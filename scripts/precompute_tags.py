import json
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = ROOT / "_posts"
OUTPUT_FILE = ROOT / "_data" / "sorted_tags.json"


def parse_scalar(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        quote = value[0]
        value = value[1:-1]
        if quote == '"':
            value = value.replace(r"\"", '"')
        return value
    return value


def parse_front_matter(post_file):
    text = post_file.read_text(encoding="utf-8-sig")
    match = re.match(r"\A---\s*\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.DOTALL)
    if not match:
        return None

    front_matter = {}
    for line in match.group(1).splitlines():
        key_match = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", line)
        if key_match:
            front_matter[key_match.group(1)] = key_match.group(2)
    return front_matter


def parse_tags(value):
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        value = value[1:-1]
    if not value:
        return []
    return [parse_scalar(tag) for tag in value.split(",") if tag.strip()]


def post_url(post_file, date):
    slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", post_file.stem)
    year, month, day = date.split("-")
    return f"/{year}/{month}/{day}/{slug}.html"


def main():
    tags = defaultdict(list)

    for post_file in POSTS_DIR.rglob("*.md"):
        front_matter = parse_front_matter(post_file)
        if not front_matter:
            continue

        title = parse_scalar(front_matter.get("title", post_file.stem))
        date_match = re.search(r"(\d{4}-\d{2}-\d{2})", post_file.stem)
        if not date_match:
            continue

        date = date_match.group(1)
        post = {
            "title": title,
            "date": date,
            "url": post_url(post_file, date),
        }

        for tag in parse_tags(front_matter.get("tags", "")):
            tags[tag].append(post)

    sorted_tags = []
    for name, posts in tags.items():
        posts.sort(key=lambda post: post["date"], reverse=True)
        sorted_tags.append({
            "name": name,
            "count": len(posts),
            "posts": posts,
        })

    sorted_tags.sort(
        key=lambda tag: (-tag["count"], tag["name"].casefold(), tag["name"])
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(
        json.dumps(sorted_tags, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Generated {OUTPUT_FILE.relative_to(ROOT)} with {len(sorted_tags)} tags")


if __name__ == "__main__":
    main()
