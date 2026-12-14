"""Check repository links without sending private paths to external services."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

root = Path.cwd()
errors = []
for document in root.rglob("*.md"):
    for target in re.findall(r"\]\(([^ )]+)", document.read_text(encoding="utf-8")):
        url = urlsplit(target)
        if url.scheme or url.netloc:
            valid = url.scheme == "https" and url.hostname and not url.username
        else:
            path = (document.parent / unquote(url.path)).resolve() if url.path else document
            valid = path.is_relative_to(root) and path.exists()
        if not valid:
            errors.append(f"{document.relative_to(root)} has an invalid or missing link")
if errors:
    raise SystemExit("\n".join(errors))
