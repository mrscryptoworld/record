#!/usr/bin/env python3
"""Re-check Mrs. Crypto's record. Anyone can run it on a clone of the record.

Usage:
    python3 tools/verify.py                  check every run
    python3 tools/verify.py --fingerprint F  print the SHA-256 fingerprint of a file

It checks that:
  - runs are numbered 0001, 0002, ... with no gaps (a deleted run shows up);
  - every file of every run matches the fingerprint written in its run.json;
  - the soul and input inside each request match their fingerprints;
  - each run asked for the pinned model, and which model and provider answered;
  - her answer follows the format of its room (a broken format is reported,
    not hidden: her answer is hers).
Sealed runs (unreleased film lines) show only fingerprints; once their files are
published into the run folder, they are checked like any other run.

Only standard Python 3 is needed. Exit code 0 means no problems were found.
"""
import argparse
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
RUNS = ROOT / "runs"
PINNED_MODEL = "anthropic/claude-opus-5.5-20260921"
FORMATS = {
    "signing": re.compile(r"^\s*SIGNATURE:\s*(signed|objected)\s*\nREASON:\s*\S.*", re.S),
    "film-line": re.compile(r"^\s*LINE:\s*\S.*\nWHY:\s*\S.*", re.S),
}
ROOM_HEADERS = {"signing": "Room B — Signing.\n\n", "film-line": "Room A — Film lines.\n\n"}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class Report:
    def __init__(self):
        self.problems = 0
        self.notes = 0

    def ok(self, msg):
        print(f"  ok      {msg}")

    def note(self, msg):
        self.notes += 1
        print(f"  note    {msg}")

    def bad(self, msg):
        self.problems += 1
        print(f"  PROBLEM {msg}")


def check_file(rep, folder, name, expected, label):
    path = folder / name
    if not path.exists():
        return None
    data = path.read_bytes()
    if sha256(data) == expected:
        rep.ok(f"{label} matches its fingerprint")
    else:
        rep.bad(f"{label} does not match its fingerprint in run.json")
    return data


def check_run(rep, folder):
    try:
        run = json.loads((folder / "run.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        rep.bad("run.json is missing or unreadable")
        return
    room = run.get("room", "?")
    status = run.get("status", "?")
    print(f"  room {room}, status {status}, {run.get('started_at', '?')}")

    if run.get("run") != int(folder.name):
        rep.bad(f"run.json says run {run.get('run')}, folder is {folder.name}")
    if run.get("model_requested") == PINNED_MODEL:
        rep.ok(f"asked for the pinned model {PINNED_MODEL}")
    else:
        rep.note(f"asked for {run.get('model_requested')} (pinned model is {PINNED_MODEL}); "
                 "a model change must be a recorded change")

    request = check_file(rep, folder, "request.json", run.get("request_sha256"), "request")
    if request is None:
        if run.get("sealed"):
            rep.note("sealed: only fingerprints are public until release")
        else:
            rep.bad("request.json is missing")
    else:
        try:
            messages = json.loads(request)["messages"]
            system, user = messages[0]["content"], messages[1]["content"]
            if sha256(system.encode("utf-8")) == run.get("soul_sha256"):
                rep.ok(f"soul sent matches fingerprint {run.get('soul_sha256')}")
            else:
                rep.bad("the soul inside the request does not match soul_sha256")
            header = ROOM_HEADERS.get(room, "")
            given = user[len(header):] if user.startswith(header) else None
            if given is not None and sha256(given.encode("utf-8")) == run.get("input_sha256"):
                rep.ok("input sent matches its fingerprint")
            else:
                rep.bad("the input inside the request does not match input_sha256")
        except (ValueError, KeyError, IndexError, TypeError):
            rep.bad("request.json is not a readable request")

    if status == "error":
        if check_file(rep, folder, "error.json", run.get("error_sha256"), "error record") is None \
                and not run.get("sealed"):
            rep.bad("error.json is missing")
        rep.note("this attempt failed; it stays in the record and keeps its number")
        return

    response = check_file(rep, folder, "response.json", run.get("response_sha256"), "response")
    if response is None:
        if not run.get("sealed"):
            rep.bad("response.json is missing")
        return
    try:
        resp = json.loads(response)
        answer = resp["choices"][0]["message"]["content"] or ""
    except (ValueError, KeyError, IndexError, TypeError):
        rep.bad("response.json is not a readable response")
        return
    if sha256(answer.encode("utf-8")) != run.get("answer_sha256"):
        rep.bad("her answer does not match answer_sha256")
    if "answer" in run and run["answer"] != answer:
        rep.bad("the answer shown in run.json differs from the response")
    answered = resp.get("model", "")
    if answered and not answered.startswith(PINNED_MODEL.split("-2026")[0]):
        rep.note(f"answered by model {answered}")
    else:
        rep.ok(f"answered by {answered or '?'} via provider {resp.get('provider', '?')}")
    fmt = FORMATS.get(room)
    if fmt and fmt.match(answer):
        rep.ok("answer follows the room's format")
    elif fmt:
        rep.note("answer does not follow the room's format (recorded as she gave it)")


def main() -> int:
    ap = argparse.ArgumentParser(description="Re-check MC's record.")
    ap.add_argument("--fingerprint", type=pathlib.Path, metavar="FILE",
                    help="print the SHA-256 fingerprint of FILE and stop")
    args = ap.parse_args()

    if args.fingerprint:
        print(f"{sha256(args.fingerprint.read_bytes())}  {args.fingerprint}")
        return 0

    rep = Report()
    folders = sorted(p for p in RUNS.iterdir() if p.is_dir()) if RUNS.exists() else []
    numbers = []
    for p in folders:
        if p.name.isdigit() and len(p.name) == 4:
            numbers.append(int(p.name))
        else:
            print(f"runs/{p.name}")
            rep.bad("folder name is not a 4-digit run number")
    if numbers:
        missing = sorted(set(range(1, max(numbers) + 1)) - set(numbers))
        if missing:
            print("numbering")
            rep.bad("missing run numbers: " + ", ".join(f"{n:04d}" for n in missing))
    for n in sorted(numbers):
        print(f"run #{n:04d}")
        check_run(rep, RUNS / f"{n:04d}")

    print()
    print(f"{len(numbers)} runs checked: {rep.problems} problems, {rep.notes} notes.")
    return 1 if rep.problems else 0


if __name__ == "__main__":
    sys.exit(main())
