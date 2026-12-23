#!/usr/bin/env python3
"""One official run of Mrs. Crypto (MC).

Usage:
    python3 tools/run.py ROOM INPUT_FILE [--soul soul/soul.md] [--sealed DIR] [--dry-run]

ROOM is "signing" (room B) or "film-line" (room A).
INPUT_FILE is what she is given: the text to sign, or a film card.

What it does:
  1. Takes the next run number (0001, 0002, ...). Numbers are never reused,
     so a deleted run leaves a visible gap.
  2. Sends her soul as the system prompt and the input as the message,
     to one pinned model, through OpenRouter, asking for Anthropic as provider.
  3. Writes everything to runs/NNNN/: the exact request, the raw response
     (or the error), and run.json with the fingerprints (SHA-256) of all of it.
     A failed attempt is recorded too.

--sealed DIR is for unreleased film lines: the request and response go to DIR
(a checkout of the private repository), and the public run folder gets only
run.json, with fingerprints and without the card or her line. On release, the
two files are copied into the public folder, and verify.py checks they match.

The API key is read from the environment variable OPENROUTER_API_KEY and is
never written anywhere. Only standard Python 3 is needed.
"""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import sys
import urllib.error
import urllib.request

MODEL = "anthropic/claude-opus-5.5-20260921"   # pinned: changing it is a recorded change
PROVIDER = {"order": ["anthropic"], "allow_fallbacks": False}
API_URL = os.environ.get("MC_API_URL", "https://openrouter.ai/api/v1/chat/completions")
MAX_TOKENS = 2000
ROOMS = {"signing": "B — Signing", "film-line": "A — Film lines"}

ROOT = pathlib.Path(__file__).resolve().parent.parent
RUNS = ROOT / "runs"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def to_bytes(obj) -> bytes:
    return (json.dumps(obj, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def next_number() -> int:
    if not RUNS.exists():
        return 1
    numbers = [int(p.name) for p in RUNS.iterdir() if p.is_dir() and p.name.isdigit()]
    return max(numbers, default=0) + 1


def rel(path: pathlib.Path) -> str:
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return path.name


def build_request(room: str, soul_text: str, input_text: str) -> dict:
    return {
        "model": MODEL,
        "provider": PROVIDER,
        "max_tokens": MAX_TOKENS,
        "messages": [
            {"role": "system", "content": soul_text},
            {"role": "user", "content": f"Room {ROOMS[room]}.\n\n{input_text}"},
        ],
    }


def call_api(request_bytes: bytes, key: str):
    """Returns (raw_response_bytes, error_dict). One of them is None."""
    req = urllib.request.Request(
        API_URL,
        data=request_bytes,
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "X-Title": "Mrs. Crypto official run",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            return resp.read(), None
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")[:4000]
        return None, {"error": "http", "status": e.code, "body": body}
    except Exception as e:  # network trouble, timeout
        return None, {"error": type(e).__name__, "detail": str(e)[:1000]}


def main() -> int:
    ap = argparse.ArgumentParser(description="One official run of MC.")
    ap.add_argument("room", choices=sorted(ROOMS))
    ap.add_argument("input", type=pathlib.Path)
    ap.add_argument("--soul", type=pathlib.Path, default=ROOT / "soul" / "soul.md")
    ap.add_argument("--sealed", type=pathlib.Path, metavar="DIR",
                    help="keep request and response in DIR (private), fingerprints only in public")
    ap.add_argument("--dry-run", action="store_true",
                    help="show what would be sent; call nothing, write nothing")
    args = ap.parse_args()

    soul_bytes = args.soul.read_bytes()
    input_bytes = args.input.read_bytes()
    request = build_request(args.room, soul_bytes.decode("utf-8"), input_bytes.decode("utf-8"))
    request_bytes = to_bytes(request)

    if args.dry_run:
        print(f"Would send run #{next_number():04d} to {MODEL} (room {ROOMS[args.room]})")
        print(f"soul  {sha256(soul_bytes)}  {rel(args.soul)}")
        print(f"input {sha256(input_bytes)}  {rel(args.input)}")
        return 0

    key = os.environ.get("OPENROUTER_API_KEY", "")
    if not key:
        print("OPENROUTER_API_KEY is not set; nothing was sent and no number was used.", file=sys.stderr)
        return 2

    number = next_number()
    folder = RUNS / f"{number:04d}"
    folder.mkdir(parents=True)  # fails if it exists: a number is never used twice
    files_dir = args.sealed / "runs" / f"{number:04d}" if args.sealed else folder
    files_dir.mkdir(parents=True, exist_ok=True)

    run = {
        "run": number,
        "room": args.room,
        "sealed": bool(args.sealed),
        "model_requested": MODEL,
        "provider_requested": PROVIDER["order"][0],
        "soul_file": rel(args.soul),
        "soul_sha256": sha256(soul_bytes),
        "input_file": rel(args.input),
        "input_sha256": sha256(input_bytes),
        "request_sha256": sha256(request_bytes),
        "started_at": now(),
    }
    (files_dir / "request.json").write_bytes(request_bytes)

    raw, error = call_api(request_bytes, key)
    run["finished_at"] = now()

    if error is not None:
        error_bytes = to_bytes(error)
        (files_dir / "error.json").write_bytes(error_bytes)
        run.update(status="error", error_sha256=sha256(error_bytes))
    else:
        (files_dir / "response.json").write_bytes(raw)
        run["response_sha256"] = sha256(raw)
        try:
            resp = json.loads(raw)
            answer = resp["choices"][0]["message"]["content"] or ""
            run.update(
                status="ok",
                model_answered=resp.get("model"),
                provider_answered=resp.get("provider"),
                generation_id=resp.get("id"),
                answer_sha256=sha256(answer.encode("utf-8")),
            )
            if not args.sealed:
                run["answer"] = answer
        except (ValueError, KeyError, IndexError, TypeError):
            run["status"] = "unreadable-response"

    (folder / "run.json").write_bytes(to_bytes(run))

    print(f"Run #{number:04d}: {run['status']}")
    if run.get("answer") is not None:
        print(run["answer"])
    elif args.sealed and run["status"] == "ok":
        print("Sealed: her answer is kept private until release; its fingerprint is public.")
    return 0 if run["status"] == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
