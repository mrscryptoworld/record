#!/usr/bin/env python3
"""Commit new or changed files to the record through GitHub's API.

Used by the official-run automation. Commits made this way are signed by GitHub,
which the record's "Require signed commits" rule needs. A plain `git push` from
the automation would not be signed and would be refused.

Usage (inside GitHub Actions):
    GH_TOKEN=... GITHUB_REPOSITORY=owner/repo python3 tools/commit_run.py "message"
"""
import base64
import json
import os
import subprocess
import sys
import urllib.request


def git(*args) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def main() -> int:
    message = sys.argv[1] if len(sys.argv) > 1 else "Official run"
    repo = os.environ["GITHUB_REPOSITORY"]
    token = os.environ["GH_TOKEN"]
    branch = os.environ.get("BRANCH", "main")

    changed = [line[3:] for line in git("status", "--porcelain", "--untracked-files=all").splitlines()
               if line[:2] in ("??", " M", "M ", "A ")]
    if not changed:
        print("Nothing to commit.")
        return 0

    additions = []
    for path in changed:
        with open(path, "rb") as f:
            additions.append({"path": path, "contents": base64.b64encode(f.read()).decode()})

    query = """mutation($input: CreateCommitOnBranchInput!) {
      createCommitOnBranch(input: $input) { commit { oid url } } }"""
    variables = {"input": {
        "branch": {"repositoryNameWithOwner": repo, "branchName": branch},
        "message": {"headline": message},
        "expectedHeadOid": git("rev-parse", "HEAD").strip(),
        "fileChanges": {"additions": additions},
    }}
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        result = json.loads(resp.read())
    if result.get("errors"):
        print(json.dumps(result["errors"], indent=2), file=sys.stderr)
        return 1
    commit = result["data"]["createCommitOnBranch"]["commit"]
    print(f"Committed {len(additions)} files: {commit['url']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
