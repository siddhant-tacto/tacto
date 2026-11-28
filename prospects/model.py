"""The fit model: which US manufacturers need Tacto first.

THESIS: Tariffs put a number on the procurement problem. Tacto's savings scale
with purchased spend times part complexity, and tariffs just raised the price
of both. So the next US customers are mid-market discrete manufacturers that
buy many custom (drawing) parts from many suppliers and have told investors,
in dollars, what tariffs cost them.

TEST:   "Did the company put a dollar figure on its tariff hit, and does it
         buy engineered parts from many suppliers?"

Why (economics, not vibes):
 1. Purchased parts are the biggest cost line. More than half of a product's
    cost comes from suppliers, so on an 8% operating margin with 55% of
    revenue bought in, a 3% purchasing saving lifts operating profit ~20%.
 2. A disclosed tariff hit is a CFO-level mandate with a number on it. The
    cost-down target is gone, someone owns getting it back, and that person
    is in the market for help now.
 3. Drawing parts have no market price. Suppliers quote custom parts with an
    information edge; should-cost models and benchmarks remove it. The more
    engineered parts a firm buys, the bigger the gap Tacto closes.
 4. Mid-market, not giants. Fortune 100 firms run big category teams on
    incumbent suites; a $300M-$5B manufacturer has thousands of parts and
    suppliers but a small team on spreadsheets and email. That is the
    Mittelstand profile Tacto already wins in Europe.

One JSON line per company in data/candidates_*.jsonl. Fields:
  company, domain, ticker, hq, segment, revenue_usd (latest fiscal year, number or null),
  person, title, linkedin,
  tariff_evidence   quote with $ or % figure from 10-K/10-Q/earnings call/press release ("" if none)
  tariff_quantified true if a $ or margin figure is disclosed
  tariff_usd        the disclosed $ figure (set in overrides.json); tariff_pct for a disclosed margin hit
  parts_profile     what they buy: e.g. "castings, machined parts, electronics from many suppliers"
  complexity        "high" (engineered/drawing parts, discrete assembly) | "medium" | "low" (commodity/process)
  sites             number of manufacturing sites (best public figure) or null
  midwest           true if HQ or major plants within a day's drive of Chicago
  signals           hiring_procurement | cost_program | supplier_reshoring  (each sourced)
  why_now, first_note, sources
"""

W_SEG = {"machinery": 10, "electronics": 10, "automotive": 10, "medtech": 10,
         "packaging": 8, "consumer-goods": 8, "food-equipment": 8, "chemicals": 5}
SWEET = (300e6, 5e9)


def tariff_share(c):
    """Disclosed tariff cost as a share of revenue (or a disclosed margin hit)."""
    if c.get("tariff_pct"):
        return c["tariff_pct"]
    if c.get("tariff_usd") and c.get("revenue_usd"):
        return c["tariff_usd"] / c["revenue_usd"]
    return None


def pts_tariff(c):
    """Bigger hit, bigger mandate: >=1% of revenue 25, 0.3-1% 18, smaller 12, unquantified 8."""
    if not c.get("tariff_evidence"):
        return 0
    sh = tariff_share(c) if c.get("tariff_quantified") else None
    if sh is None:
        return 8
    return 25 if sh >= 0.01 else 18 if sh >= 0.003 else 12


def pts_size(rev):
    if not rev:
        return 6
    if SWEET[0] <= rev <= SWEET[1]:
        return 15
    return 8 if rev < SWEET[0] or rev <= 8e9 else 0


def pts_sites(n):
    if not n:
        return 4
    return 10 if n >= 10 else 7 if n >= 5 else 4


def score(c):
    s = pts_tariff(c)
    s += {"high": 20, "medium": 10, "low": 3}.get(c.get("complexity"), 8)
    s += pts_size(c.get("revenue_usd"))
    s += pts_sites(c.get("sites"))
    s += W_SEG.get(c.get("segment"), 5)
    s += 10 if c.get("midwest") else 0
    sig = set(c.get("signals") or [])
    s += 10 if "hiring_procurement" in sig else 5 if sig else 0
    return min(100, s)


def tier(p):
    return "A" if p >= 75 else "B" if p >= 60 else "C"


def disqualify(c, excl):
    n = c.get("company", "").lower()
    for g, names in excl.items():
        if g.startswith("_"):
            continue
        if any(x.lower() == n for x in names):
            return f"excluded: {g}"
    if c.get("revenue_usd") and c["revenue_usd"] > 10e9:
        return "too big: builds procurement in-house"
    if not c.get("sources"):
        return "no source"
    if not c.get("person"):
        return "no named decision-maker"
    return ""
