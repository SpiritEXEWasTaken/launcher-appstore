"""Checks catalog.json before it reaches anyone's launcher: python3 scripts/validate.py"""
import json
import re
import sys
from urllib.parse import urlparse

FIELDS = {"url", "name", "description", "hint", "pkg", "direct"}
REPO_HOSTS = {"github.com", "gitlab.com", "codeberg.org"}
errors = []
try:
    data = json.load(open("catalog.json", encoding="utf-8"))
except Exception as e:
    sys.exit(f"catalog.json isn't valid JSON: {e}")
if data.get("version") != 1 or not isinstance(data.get("apps"), list) or not data["apps"]:
    sys.exit('catalog.json needs "version": 1 and a non-empty "apps" list')
seen = set()
for i, app in enumerate(data["apps"]):
    where = f"apps[{i}] ({app.get('name', '?')})"
    if not isinstance(app, dict):
        errors.append(f"{where}: must be an object"); continue
    for f in ("url", "name", "description"):
        if not isinstance(app.get(f), str) or not app[f].strip():
            errors.append(f"{where}: needs a non-empty \"{f}\"")
    if extra := set(app) - FIELDS:
        errors.append(f"{where}: unknown field(s) {sorted(extra)}")
    url = app.get("url", "")
    u = urlparse(url)
    if "direct" in app and urlparse(app["direct"]).scheme != "https":
        errors.append(f"{where}: direct must be an https link to the latest APK")
    if u.scheme != "https":
        errors.append(f"{where}: url must be https")
    elif "direct" not in app and not (u.netloc in REPO_HOSTS or u.netloc.endswith("f-droid.org") or u.path.endswith(".apk")
              or u.netloc == "api.sidequestvr.com" or "gitea" in u.netloc or "forgejo" in u.netloc):
        errors.append(f"{where}: url should be a GitHub/GitLab/Codeberg repo, an f-droid.org page or a direct APK link (or add \"direct\")")
    if url.lower().rstrip("/") in seen:
        errors.append(f"{where}: duplicate url")
    seen.add(url.lower().rstrip("/"))
    if "pkg" in app and not re.fullmatch(r"[A-Za-z][\w]*(\.[A-Za-z][\w]*)+", app["pkg"]):
        errors.append(f"{where}: pkg doesn't look like an Android package name")
if errors:
    sys.exit("\n".join(errors))
print(f"catalog.json OK: {len(data['apps'])} apps")
