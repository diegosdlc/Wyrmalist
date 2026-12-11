#!/usr/bin/env python3
"""Assemble Pages from Godot build artifacts. Never execute preview code."""
import hashlib
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import quote

REPO = os.environ["GITHUB_REPOSITORY"]
STATE = Path(sys.argv[1]).resolve()
SITE = Path(sys.argv[2]).resolve()
ARTIFACT = "wyrmalist-godot-web"
FILES = ("index.html", "index.js", "index.wasm", "index.pck")
EXCLUDED = {"pages-state", "gh-pages", "feat/deki-counter"}

def gh(*args):
    return subprocess.check_output(["gh", *args], text=True)

def api(endpoint, **fields):
    args = ["api", "-X", "GET", endpoint]
    for key, value in fields.items():
        args += ["-f", f"{key}={value}"]
    return json.loads(gh(*args))

def pages(endpoint):
    data = json.loads(gh("api", "--paginate", "--slurp", endpoint))
    return [item for page in data for item in page]

def key(branch):
    return hashlib.sha256(branch.encode()).hexdigest()

def usable(folder):
    return all((folder / f).is_file() and (folder / f).stat().st_size
               for f in FILES)

def metadata(folder):
    p = folder / "build.json"
    return json.loads(p.read_text()) if p.is_file() and usable(folder) else {}

def refresh(branch, head, target):
    old = metadata(target)
    if old.get("sha") == head:
        return old
    # Prefer the exact current head; if its build is unavailable, keep the last
    # usable version (including initial bootstrap from a previous same-branch run).
    runs = api(f"repos/{REPO}/actions/runs", branch=branch, per_page=50)["workflow_runs"]
    runs = [r for r in runs if r["name"] == "Godot CI"
            and r["status"] == "completed"
            and r["event"] in ("push", "pull_request", "workflow_dispatch")
            and (r.get("head_repository") or {}).get("full_name") == REPO
            and r.get("head_branch") == branch]
    runs.sort(key=lambda r: (r["head_sha"] == head, r["created_at"]), reverse=True)
    for run in runs:
        sha = run["head_sha"]
        if sha != head and old:
            continue
        artifacts = api(f"repos/{REPO}/actions/runs/{run['id']}/artifacts",
                        name=ARTIFACT)["artifacts"]
        if not any(a["name"] == ARTIFACT and not a["expired"] for a in artifacts):
            continue
        with tempfile.TemporaryDirectory() as tmp:
            incoming = Path(tmp)
            subprocess.run(["gh", "run", "download", str(run["id"]), "--repo", REPO,
                            "--name", ARTIFACT, "--dir", tmp], check=True)
            if not usable(incoming):
                raise RuntimeError(f"Incomplete web artifact from run {run['id']}")
            with (incoming / "index.wasm").open("rb") as f:
                if f.read(4) != b"\x00asm":
                    raise RuntimeError("Not a WebAssembly binary")
            if target.exists():
                shutil.rmtree(target)
            target.mkdir(parents=True)
            for source in incoming.iterdir():
                if source.is_symlink() or not source.is_file() or not re.fullmatch(r"index(?:[.][A-Za-z0-9_-]+)+", source.name):
                    raise RuntimeError(f"Unexpected web artifact entry: {source.name}")
                shutil.copyfile(source, target / source.name)
            info = {"branch": branch, "sha": sha, "run": run["id"]}
            (target / "build.json").write_text(json.dumps(info, indent=2) + "\n")
            return info
    return old

def safe_branch(branch):
    parts = branch.split("/")
    return (all(re.fullmatch(r"[A-Za-z0-9._-]+", p) and p not in (".", "..")
                for p in parts)
            and parts[0] != "index.html"
            and not re.fullmatch(r"pr-[0-9]+", parts[0]))

def index(path, title, links):
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = "".join(f'<li><a href="{html.escape(url, quote=True)}">{html.escape(label)}</a></li>'
                   for url, label in links)
    path.write_text(f'<!doctype html><meta charset="utf-8"><title>{title}</title>'
                    f'<h1>{title}</h1><ul>{rows}</ul>', encoding="utf-8")

branches = {b["name"]: b["commit"]["sha"] for b in
            pages(f"repos/{REPO}/branches?per_page=100") if b["name"] not in EXCLUDED}
prs = pages(f"repos/{REPO}/pulls?state=open&per_page=100")
prs = [p for p in prs if (p["head"].get("repo") or {}).get("full_name") == REPO]
cache = STATE / "builds-godot"
cache.mkdir(parents=True, exist_ok=True)
active_keys = {key(branch) for branch in branches}
for folder in cache.iterdir():
    if folder.is_dir() and folder.name not in active_keys:
        shutil.rmtree(folder)
if SITE.exists():
    shutil.rmtree(SITE)
SITE.mkdir(parents=True)

links = []
published = {}
for branch, head in sorted(branches.items()):
    target = cache / key(branch)
    info = refresh(branch, head, target)
    if not info:
        print(f"No valid web build: {branch}")
        continue
    published[branch] = (target, info)
    if branch == "main":
        shutil.copytree(target, SITE, dirs_exist_ok=True)
    elif safe_branch(branch):
        dest = SITE / "preview" / branch
        shutil.copytree(target, dest)
        url = "/".join(quote(p, safe="") for p in branch.split("/")) + "/"
        status = "" if info["sha"] == head else " (last successful build)"
        links.append((url, branch + status))
    else:
        print(f"Branch name requires PR-number alias: {branch}")

for pr in prs:
    branch = pr["head"]["ref"]
    if branch not in published:
        continue
    target, info = published[branch]
    name = f"pr-{pr['number']}"
    shutil.copytree(target, SITE / "preview" / name)
    links.append((name + "/", f"PR #{pr['number']} — {branch}"))

index(SITE / "preview" / "index.html", "Wyrmalist previews", links)
if "main" not in published:
    index(SITE / "index.html", "Wyrmalist — stable build not published yet",
          [("preview/", "Development previews")])
(SITE / ".nojekyll").touch()
