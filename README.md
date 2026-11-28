# tacto-prospects

Which US manufacturers need [Tacto](https://www.tacto.ai/us) first? A small, rerunnable prospect model built for my application to Tacto's Founder's Associate (Business Development) role in Chicago (Siddhant Tiwary, [siddhanttiwary.com](https://siddhanttiwary.com)).

## The idea first

**Tariffs put a dollar figure on the procurement problem.** Tacto's savings scale with purchased spend times part complexity, and tariffs just raised the price of both. So the first US customers are mid-market discrete manufacturers that buy many engineered parts from many suppliers and have already told investors, in dollars, what tariffs cost them.

**The test:** did the manufacturer put a dollar figure on its tariff hit, and does it buy engineered parts from many suppliers?

Why that test works:
1. **Purchased parts are the biggest cost line.** More than half of a product's cost comes from suppliers. On an 8% operating margin with 55% of revenue bought in, a 3% purchasing saving lifts operating profit by about 20% (0.55 x 3% = 1.65 points on 8).
2. **A disclosed tariff hit is a mandate with a number on it.** Once a CFO says "$20 million" on a call, the cost-down target is gone and someone owns getting it back.
3. **Drawing parts have no market price.** Suppliers quote custom castings and machined parts with an information edge; should-cost models and benchmarks close it.
4. **Mid-market, not giants.** A $300M to $5B manufacturer has thousands of parts and suppliers but a small team on spreadsheets and email: the Mittelstand profile Tacto already wins in Europe, and the Midwest is full of it.

## The model (out of 100, `prospects/model.py`)

| Factor | Points |
|---|---|
| Tariff hit disclosed: 1%+ of revenue 25, 0.3%+ 18, smaller 12, unquantified 8 | 25 |
| Buys engineered / drawing parts (high 20, medium 10) | 20 |
| Revenue $300M to $5B | 15 |
| Plants: 10+ 10, 5+ 7 | 10 |
| Industry Tacto already serves | 10 |
| Midwest (a drive from the River North office) | 10 |
| Why now: hiring sourcing staff 10, cost program or reshoring 5 | 10 |

A = 75+, B = 60-74. Excluded (`data/exclusions.json`): Tacto's published customers, procurement software vendors, and giants over $10B revenue.

## Results (2026-11-28)

20 manufacturers checked against their own 10-Ks, 10-Qs and earnings calls, 20 ranked, 9 tier A.

| # | Company | Person | Segment | Their tariff number | Fit |
|---|---|---|---|---|---|
| 1 | Tennant Company | Fay West (Senior Vice President and Chief Financial Off) | machinery | Q2 2025 call (Aug 7, 2025), CFO Fay West: "Based on current tariffs in place, we estimate  | A 100 |
| 2 | LCI Industries | Lillian D. Etzkorn (Executive Vice President and Chief Financial ) | automotive | "Higher material costs related to tariffs and higher freight costs, which negatively impac | A 95 |
| 3 | Strattec Security Corporation | Jennifer Slater (President and Chief Executive Officer) | automotive | "incremental tariffs, which are now estimated to be a $5 million to $7 million increase in | A 92 |
| 4 | Hyster-Yale | Tracy S. Hixson (Vice President, Global Supply Chain) | machinery | FY2025 10-K: "tariffs implemented in 2025 which led to the Company incurring approximately | A 90 |
| 5 | Park-Ohio Holdings | Patrick W. Fogarty (Vice President and Chief Financial Officer) | machinery | Q2 2025 call (Aug 7, 2025), CFO Patrick Fogarty: "expect to fully recover our tariff costs | A 84 |
| 6 | Columbus McKinnon | David J. Wilson (President and Chief Executive Officer) | machinery | Q1 FY2026 release (Jul 30, 2025): "Net sales of $235.9 million ... includes a tariff impac | A 83 |
| 7 | The Middleby Corporation | Bryan E. Mittelman (Chief Financial Officer) | food-equipment | "The adverse net impact to EBITDA in Q3 was approximately $12 million, and we estimate tha | A 81 |
| 8 | Wabash National Corporation | Michael N. Pettit (Senior Vice President, Chief Growth Officer) | automotive | "While Wabash avoided direct exposure to tariffs, it has incurred $1 million in tariff-rel | A 77 |
| 9 | Twin Disc | Jeffrey S. Knutson (Vice President - Finance, Chief Financial Off) | machinery | FY2026 10-K (year ended June 30, 2026): "The Company's margin percentage was diluted by ap | A 77 |
| 10 | Manitowoc Company | Brian P. Regan (Executive Vice President and Chief Financial ) | machinery | FY2025 10-K: gross profit "partially offset by lower absorbed costs due to lower manufactu | B 74 |
| 11 | Stoneridge, Inc. | Matthew R. Horvath (Chief Financial Officer and Treasurer) | automotive | "approximately $1.0 million of tariff-related expenses based on current tariff policies, n | B 74 |
| 12 | Astec Industries | Brian J. Harris (Chief Financial Officer) | machinery | Q3 2026 10-Q: "higher manufacturing and other period costs, inclusive of freight, duties a | B 73 |
| 13 | Gentherm Incorporated | Jonathan Douyard (Executive Vice President, Chief Financial Off) | automotive | "timing disconnects between tariff expense and recovery, as well as dilution from the pass | B 71 |
| 14 | Integer Holdings Corporation | John Harris (Executive Vice President, Global Operations a) | medtech | "We continue to estimate an impact of $1 to $5 million on full year adjusted operating inc | B 67 |
| 15 | Helios Technologies | Jeremy Evans (Executive Vice President, Chief Financial Off) | machinery | "the total estimated impact of direct tariff cost to the second half of 2025 has been redu | B 67 |
| 16 | Douglas Dynamics | Sarah C. Lauber (Executive Vice President, Chief Financial Off) | machinery | Q2 2026 10-Q: "approximately $0.9 million in refunds have been received, and a receivable  | B 67 |
| 17 | Enerpac Tool Group | Eric T. Chack (Executive Vice President - Operations (overse) | machinery | FY2026 10-K: "We estimate the amount of the probable refund to be $ 7.2 million" of previo | B 67 |
| 18 | Titan International | Tony C. Eheli (SVP and Chief Financial Officer) | machinery | Q3 2026 10-Q: "Total net tariff refund recoveries recognized during the nine months ended  | B 60 |
| 19 | Knowles Corporation | Daniel J. Giesecke (Senior Vice President & Chief Operating Offic) | electronics | "our total exposure to tariffs is less than 5% of revenue and 3% of cost of goods sold." ( | B 60 |
| 20 | Littelfuse, Inc. | Abhishek Khandelwal (Executive Vice President and Chief Financial ) | electronics | Transportation "Adjusted EBITDA margin for the third quarter 2025 decreased to 16.8% (-220 | C 57 |

Full rows with first notes and sources: [`out/ranked.csv`](out/ranked.csv). Two-page summary: [`out/Tacto_First30Days.pdf`](out/Tacto_First30Days.pdf).

**Honest caveats:**
- Only Hyster-Yale (Tracy Hixson, VP Global Supply Chain) and Enerpac (EVP Operations, who the 10-K says oversees procurement) have a procurement leader named publicly. The other rows name the CFO or CEO who discussed tariffs or signed the 10-K; finding the VP of supply chain is week-one work.
- The universe is public mid-caps, because their tariff numbers are on the record. Tacto's real sweet spot also includes private and family-owned manufacturers, which this method cannot see.
- LCI's $75.8M combines tariffs and freight; Astec's $29.2M combines freight, duties and tariffs (partial credit). Enerpac, Titan and Douglas Dynamics disclosed IEEPA tariff refunds, which prove import exposure but are not an ongoing cost (partial credit).
- A few quotes come from third-party transcripts (Motley Fool, Investing.com) or press (Trucking Dive), noted in the sources. Hiring was checked only where noted.
- Nothing has been sent to anyone.

## Pipeline

```
RESEARCH-BRIEF.md          what each research pass verifies, field by field
data/candidates_*.jsonl    one verified row per manufacturer, with sources
data/overrides.json        hand-set tariff sizing, partial-credit calls, first notes
python3 -m prospects.build         -> out/ranked.csv, out/Tacto_First30Days.pdf
python3 -m prospects.jobs <slug>   hiring check (Ashby/Greenhouse/Lever)
```
