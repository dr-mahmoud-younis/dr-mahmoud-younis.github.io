#!/usr/bin/env python3
"""Upload / replace the T1D immunotherapy article, reel and updated site pages.

Usage:
    export GITHUB_TOKEN=ghp_xxxxxxxx    # token with Contents: read & write
    python3 upload_to_github.py

Only the files listed in FILES are touched. Existing files are replaced
(the current blob sha is fetched automatically).
"""
import base64
import json
import os
import sys
import urllib.error
import urllib.request

OWNER = "dr-mahmoud-younis"
REPO = "dr-mahmoud-younis.github.io"
BRANCH = "main"
MESSAGE = ("Add T1D immunotherapy article (AR/EN) + vertical reel "
           "with Egyptian Arabic voiceover")

FILES = [
    "delaying-type-1-diabetes-progression-immunotherapy-children.html",
    "reel-t1d-immunotherapy.mp4",
    "reel-t1d-immunotherapy.jpg",
    "index.html",
    "articles.html",
    "sitemap.xml",
]

TOKEN = os.environ.get("GITHUB_TOKEN", "")
if not TOKEN:
    sys.exit("Set GITHUB_TOKEN first:  export GITHUB_TOKEN=ghp_xxx")

API = f"https://api.github.com/repos/{OWNER}/{REPO}/contents"


def call(url, method="GET", payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {TOKEN}")
    req.add_header("Accept", "application/vnd.github+json")
    if data:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")


def current_sha(path):
    code, body = call(f"{API}/{path}?ref={BRANCH}")
    if code == 200 and isinstance(body, dict):
        return body.get("sha")
    return None


ok = 0
for path in FILES:
    if not os.path.exists(path):
        print(f"SKIP {path} (missing locally)")
        continue
    with open(path, "rb") as fh:
        content = base64.b64encode(fh.read()).decode()
    payload = {"message": MESSAGE, "content": content, "branch": BRANCH}
    sha = current_sha(path)
    if sha:
        payload["sha"] = sha
    code, body = call(f"{API}/{path}", "PUT", payload)
    if code in (200, 201):
        action = "replaced" if sha else "created"
        print(f"OK   {path} ({action})")
        ok += 1
    else:
        print(f"FAIL {path} (HTTP {code}): {body.get('message')}")

print(f"\n{ok}/{len(FILES)} files uploaded.")
print("Wait 1-2 minutes, then open with Ctrl+F5:")
print("  https://dr-mahmoud-younis.github.io/"
      "delaying-type-1-diabetes-progression-immunotherapy-children.html")
