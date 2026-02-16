#!/usr/bin/env python3
"""Create a new experiment post from template."""

import argparse
import re
from datetime import date
from pathlib import Path

TEMPLATE = """\
---
date: {date}
tags:
  - {tag}
---

# {title}

## Question

What is the question this experiment answers?

<!-- more -->

## Experiment

**Setup:** Describe the experimental setup here.

```python
# code here
```

**Results:**

| Method | Metric |
|:---:|:---:|
| A | ... |
| B | ... |

## What I Learned

- Key takeaway 1
- Key takeaway 2

## References

- [Paper title](url)
"""

def slugify(title: str) -> str:
    slug = title.lower().strip()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"[\s_]+", "-", slug)
    slug = re.sub(r"-+", "-", slug)
    return slug.strip("-")

def main():
    parser = argparse.ArgumentParser(description="Scaffold a new experiment post")
    parser.add_argument("title", help="Experiment title")
    parser.add_argument("--tag", default="experiment", help="Initial tag (default: experiment)")
    args = parser.parse_args()

    posts_dir = Path(__file__).resolve().parent.parent / "docs" / "blog" / "posts"
    posts_dir.mkdir(parents=True, exist_ok=True)

    filename = f"{slugify(args.title)}.md"
    filepath = posts_dir / filename

    if filepath.exists():
        print(f"Error: {filepath} already exists")
        raise SystemExit(1)

    content = TEMPLATE.format(
        date=date.today().isoformat(),
        title=args.title,
        tag=args.tag,
    )
    filepath.write_text(content)
    print(f"Created: {filepath}")

if __name__ == "__main__":
    main()
