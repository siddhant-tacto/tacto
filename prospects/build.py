"""Score verified US manufacturers; write out/ranked.csv and the 2-page PDF.

  python3 -m prospects.build
"""
import csv, html, json, subprocess
from pathlib import Path
from .model import score, tier, disqualify

ROOT = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SEG = {"machinery": "Machinery & industrial equipment", "automotive": "Vehicles & auto parts", "electronics": "Electronics",
       "medtech": "Medical technology", "food-equipment": "Food equipment", "packaging": "Packaging",
       "consumer-goods": "Consumer goods", "chemicals": "Chemicals"}
STATS = {}


def load():
    rows, seen = [], set()
    for f in sorted((ROOT / "data").glob("candidates*.jsonl")):
        for l in f.read_text().splitlines():
            if l.strip():
                c = json.loads(l)
                k = c["company"].lower()
                if k not in seen:
                    seen.add(k); rows.append(c)
    over = json.loads((ROOT / "data/overrides.json").read_text())
    excl = json.loads((ROOT / "data/exclusions.json").read_text())
    keep, dropped = [], []
    for c in rows:
        c.update(over.get(c["company"], {}))
        why = disqualify(c, excl)
        if why:
            dropped.append((c["company"], why)); continue
        c["score"] = score(c); c["tier"] = tier(c["score"])
        keep.append(c)
    keep.sort(key=lambda c: (-c["score"], -(c.get("revenue_usd") or 0)))
    STATS.update(verified=len(rows), kept=len(keep))
    return keep, dropped


def cut(t, n):
    t = (t or "").strip().rstrip(".")
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0].rstrip(",;:(") + "…"


def money(r):
    return f"${r/1e9:.1f}B" if r and r >= 1e9 else f"${r/1e6:.0f}M" if r else "rev n/a"


def write_csv(keep):
    cols = ["tier", "score", "company", "ticker", "hq", "segment", "revenue_usd", "person", "title", "tariff_quantified",
            "tariff_evidence", "parts_profile", "complexity", "sites", "midwest", "signals", "why_now", "first_note", "linkedin", "sources"]
    with open(ROOT / "out/ranked.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader()
        for c in keep:
            w.writerow({**c, "signals": "; ".join(c.get("signals") or []), "sources": " ".join(c.get("sources", []))})


def render(keep, top=20):
    e = html.escape
    pick = keep[:top]
    order = sorted(pick, key=lambda c: (c["segment"] != "machinery", c["segment"], -c["score"]))
    rows, last, n = [], None, 1
    for c in order:
        if c["segment"] != last:
            rows.append(f'<tr class="g"><td colspan="6">{e(SEG.get(c["segment"], c["segment"]))}</td></tr>'); last = c["segment"]
        sites = f' · {c["sites"]} plants' if c.get("sites") else ""
        rows.append(
            f'<tr><td class="n">{n}</td><td><b>{e(c["person"])}</b><br><span class="m">{e(cut(c["title"], 40))}</span></td>'
            f'<td><b>{e(c["company"])}</b><br><span class="m">{e(cut(c.get("hq") or "", 22))} · {money(c.get("revenue_usd"))}{sites}</span></td>'
            f'<td><span class="st">{e(cut(c.get("tariff_evidence") or "none found", 150))}</span></td>'
            f'<td class="q">{e(cut(c["first_note"], 175))}</td><td class="s">{c["tier"]}<br>{c["score"]}</td></tr>')
        n += 1
    page = ((ROOT / "prospects/template.html").read_text()
            .replace("{{ROWS}}", "".join(rows)).replace("{{N}}", str(len(pick)))
            .replace("{{VERIFIED}}", str(STATS["verified"]))
            .replace("{{QUANT}}", str(sum(bool(c.get("tariff_quantified")) for c in pick)))
            .replace("{{TOPA}}", str(sum(c["tier"] == "A" for c in pick))))
    (ROOT / "out/first30.html").write_text(page)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={ROOT/'out/Tacto_First30Days.pdf'}", str(ROOT / "out/first30.html")],
                   check=True, capture_output=True)


if __name__ == "__main__":
    keep, dropped = load()
    write_csv(keep); render(keep)
    print(f"kept {len(keep)} (A={sum(c['tier']=='A' for c in keep)}, B={sum(c['tier']=='B' for c in keep)}), dropped {len(dropped)}")
    for c in keep:
        print(f"  {c['tier']} {c['score']:3} {c['company']} | {c['person']}")
    for n_, w in dropped:
        print(f"  dropped {n_}: {w}")
