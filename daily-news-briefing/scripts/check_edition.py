#!/usr/bin/env python3
"""Check one edition file, or a month file, before it goes on the page.
Usage: python3 check_edition.py edition.json
"""
import json, re, sys

KEYS = ["world", "politics", "economy", "ai", "marketing", "media", "music", "sports"]
LEAGUES = ["EPL", "NBA", "MLB", "MLS", "NHL", "NFL", "WTA"]
bad = []


def words(t):
    return len(str(t).split())


def need(ok, msg):
    if not ok:
        bad.append(msg)


def url(u, where):
    need(re.fullmatch(r"https://[^\s?#\"'<>]+", u or ""), f"{where}: address must be https with no ? or #: {u}")


def text(o, where=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("url", "source"):
                url(v, f"{where}/{k}")
            else:
                text(v, f"{where}/{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            text(v, f"{where}[{i}]")
    elif isinstance(o, str):
        hit = re.search("[\"\u201c\u201d\u2018\u2013\u2014<>]", o)
        need(not hit, f"{where}: remove {hit.group(0) if hit else ''} from: {o[:60]}")


def edition(e):
    d = e.get("date", "?")
    need(re.fullmatch(r"\d{4}-\d\d-\d\d", d), f"{d}: date must be YYYY-MM-DD")
    need(isinstance(e.get("number"), int), f"{d}: number must be a whole number")
    c = e.get("cover", {})
    need(c.get("section") in KEYS, f"{d}: cover section unknown")
    need(1 <= words(c.get("headline", "")) <= 8, f"{d}: cover headline is 8 words at most")
    need(c.get("deck"), f"{d}: cover deck missing")
    need(len(c.get("lines", [])) == 4, f"{d}: cover needs 4 lines")
    need(all(x.get("section") in KEYS for x in c.get("lines", [])), f"{d}: cover line section unknown")
    got = [s.get("key") for s in e.get("sections", [])]
    need(len(got) == len(set(got)) and set(got) <= set(KEYS), f"{d}: repeated or unknown section")
    missing = [k for k in KEYS if k not in got]
    need(not missing or e.get("quiet"), f"{d}: {missing} missing and not named in quiet")
    for s in e.get("sections", []):
        k, L = s.get("key"), s.get("lead", {})
        for f in ("headline", "deck", "body", "pull", "why", "sources"):
            need(L.get(f), f"{k}: lead {f} missing")
        need(90 <= sum(map(words, L.get("body", []))) <= 180, f"{k}: lead body should be 120 to 160 words")
        need(words(L.get("headline", "")) <= 9, f"{k}: lead headline too long")
        need(2 <= len(s.get("briefs", [])) <= 4, f"{k}: 3 or 4 briefs")
        for b in s.get("briefs", []):
            need(b.get("headline") and b.get("text") and b.get("sources"), f"{k}: a brief lacks a part")
        if k == "sports":
            need([x.get("league") for x in s.get("leagues", [])] == LEAGUES, "sports: seven leagues in order")
    n = len(e.get("linkedin", []))
    need(3 <= n <= 4, f"{d}: 3 or 4 LinkedIn topics, found {n}")
    text(e, d)


data = json.load(open(sys.argv[1], encoding="utf-8"))
eds = data["editions"] if "editions" in data else [data]
for e in eds:
    if e.get("date") != "end":
        edition(e)
print("\n".join(bad) if bad else "All good")
sys.exit(bool(bad))
