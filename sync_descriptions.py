"""Copy each marked repo's GitHub description into README.md."""

import json
import os
import re
import urllib.request

OWNER = "rocjay1"
MARKER = re.compile(r"(<!-- desc:([\w.-]+) -->)(.*?)(<!-- /desc -->)")


def description(repo):
    request = urllib.request.Request(
        f"https://api.github.com/repos/{OWNER}/{repo}",
        headers={"Authorization": f"Bearer {os.environ['GH_TOKEN']}"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        text = " ".join((json.load(response)["description"] or "").split())
    if not text:
        raise SystemExit(f"{repo} has no description")
    text = text.replace("<", "&lt;").replace(">", "&gt;")
    return text if text.endswith(".") else text + "."


with open("README.md", encoding="utf-8") as file:
    readme = file.read()
readme, count = MARKER.subn(lambda m: m[1] + description(m[2]) + m[4], readme)
if not count:
    raise SystemExit("no markers in README.md")
with open("README.md", "w", encoding="utf-8") as file:
    file.write(readme)
print(f"synced {count} descriptions")
