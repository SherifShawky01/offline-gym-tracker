#!/usr/bin/env python3
"""
Splice a user's saved gym-plan.html into the current app code.

Takes the embedded videos, training log and clip ranges out of THEIR file and
drops them into index.html, so they get the newest app with their own data
already inside - no in-app import step.

    python3 merge_into.py their-gym-plan.html [-o out.html]
"""
import re, sys, json, argparse, os

TAGS = ("gymVideos", "gymData")

def extract(html, tag):
    m = re.search(r'<script id="%s"[^>]*>(.*?)</script>' % tag, html, re.S)
    if not m:
        return None
    body = m.group(1).strip()
    return body if body else None

def inject(html, tag, payload):
    # JSON is escaped so a stray "<" can never close the script tag early
    safe = payload.replace("<", "\\u003c")
    pat = re.compile(r'(<script id="%s"[^>]*>)(.*?)(</script>)' % tag, re.S)
    if not pat.search(html):
        raise SystemExit("target index.html has no #%s tag" % tag)
    return pat.sub(lambda m: m.group(1) + safe + m.group(3), html, count=1)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source", help="the saved gym-plan.html holding your videos")
    ap.add_argument("-t", "--target", default=os.path.join(os.path.dirname(__file__), "..", "index.html"))
    ap.add_argument("-o", "--out", default="gym-plan.html")
    a = ap.parse_args()

    src = open(a.source, encoding="utf-8", errors="replace").read()
    dst = open(a.target, encoding="utf-8").read()

    for tag in TAGS:
        raw = extract(src, tag)
        if raw is None:
            print("  %-10s not found in source - leaving target's empty" % tag)
            continue
        try:
            obj = json.loads(raw)
        except json.JSONDecodeError as e:
            raise SystemExit("could not parse #%s from source: %s" % (tag, e))

        if tag == "gymVideos":
            mb = sum(len(v) * 0.75 for v in obj.values()) / 1048576
            print("  %-10s %d videos, %.1f MB" % (tag, len(obj), mb))
        else:
            print("  %-10s %d sessions, %d clip ranges"
                  % (tag, len(obj.get("history", [])), len(obj.get("clips", {}) or {})))
        dst = inject(dst, tag, json.dumps(obj, separators=(",", ":")))

    open(a.out, "w", encoding="utf-8").write(dst)
    print("\nwrote %s (%.1f MB)" % (a.out, os.path.getsize(a.out) / 1048576))

if __name__ == "__main__":
    main()
