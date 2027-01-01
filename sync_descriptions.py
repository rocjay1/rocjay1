"""Copy each marked repo's GitHub description into README.md.

A line whose repo is deleted or archived is removed.
"""

import json
import os
import re
import urllib.error
import urllib.request

OWNER = "rocjay1"
MARKER = re.compile(r"(<!-- desc:([\w.-]+) -->)(.*?)(<!-- /desc -->)")


def fetch(repo):
    request = urllib.request.Request(
        f"https://api.github.com/repos/{OWNER}/{repo}",
        headers={"Authorization": f"Bearer {os.environ['GH_TOKEN']}"},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        if error.code in (404, 410):
            return None
        raise


def description(repo, data):
    text = " ".join((data["description"] or "").split())
    if not text:
        raise SystemExit(f"{repo} has no description")
    text = text.replace("<", "&lt;").replace(">", "&gt;")
    return text if text.endswith(".") else text + "."


with open("README.md", encoding="utf-8") as file:
    readme = file.read()
lines, count, removed = [], 0, []
for line in readme.splitlines(keepends=True):
    match = MARKER.search(line)
    if not match:
        lines.append(line)
        continue
    data = fetch(match[2])
    if data is None or data.get("archived"):
        removed.append(match[2])
        continue
    count += 1
    lines.append(MARKER.sub(lambda m: m[1] + description(m[2], data) + m[4], line))
if not count:
    raise SystemExit("no markers in README.md")
with open("README.md", "w", encoding="utf-8") as file:
    file.write("".join(lines))
print(f"synced {count} descriptions, removed {removed or 'none'}")
