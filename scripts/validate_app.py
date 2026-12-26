#!/usr/bin/env python3
"""Validate data/apps/*.toml self-submissions. Stdlib only."""
import sys, tomllib, urllib.request, pathlib
REQ = ["name","repo","download","category","price","desc_en","desc_zh"]
CATS = {"music-video","files","everyday","downloads","system","ai","latest","dev"}
def head(url):
    try:
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent":"rustystore-ci"})
        with urllib.request.urlopen(req, timeout=15) as r: return r.status < 400
    except Exception: return False
def main(paths):
    bad = 0
    for p in paths:
        if pathlib.Path(p).name.startswith("_"): continue
        try: d = tomllib.load(open(p,"rb"))
        except Exception as e: print(p,"TOML error",e); bad+=1; continue
        for k in REQ:
            if not str(d.get(k,"")).strip(): print(p,"missing",k); bad+=1
        if d.get("category") not in CATS: print(p,"bad category"); bad+=1
        if d.get("price") not in {"free","iap","paid"}: print(p,"bad price"); bad+=1
        repo = str(d.get("repo","")).rstrip("/")
        if repo.startswith("https://github.com/"):
            slug = repo.removeprefix("https://github.com/")
            if not head(f"https://raw.githubusercontent.com/{slug}/HEAD/Cargo.toml"):
                print(p,"no Cargo.toml at repo root (maintainer: check subdir / official Rust statement)")
        for k in ("repo","download"):
            if d.get(k) and not head(str(d[k])): print(p,k,"not reachable"); bad+=1
    print("FAIL" if bad else "OK"); return 1 if bad else 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
