# College-town profiles · November 29, 2026

[Grinnell College](../../places/grinnell.md) · [Florida State University, Tallahassee Main](../../places/tallahassee.md)

| Question | Grinnell | Tallahassee |
|---|---|---|
| Where students lived, fall 2023 | 88% of all degree-seeking undergraduates in college-affiliated housing. Among first-time first-years, 100%. | 20.6% of all degree-seeking undergraduates in university-affiliated housing. Among first-time first-years, 79.1%. |
| Basic room and food commitment, 2026–27 | $4,158 basic room plus $4,734 required first-year dining per semester. Released private renters generally owe at least $1,955/semester for dining. | $4,275/semester for the shared-bath double in 13 halls, $3,820 in Salley. Students can rent privately and can decline the meal plan. |
| One house with two roommates | 1425 5th Ave, $1,200 whole, $400 each/month over a listed 12-month lease. | 1813 Honeysuckle Dr, $1,800 whole, $600 each/month, advertised for August 18, 2027. Lease end unpublished. |
| Two meals outside the dining hall | $7.15 for a diner breakfast. $9.25 for a beef burrito at lunch. | $7 for an egg-and-cheese sandwich. $11.55 for a pressed Cubano. |
| Buying groceries | Downtown McNally’s takes dining dollars. The college shuttle lists four grocery stops. | Publix at Gaines Street Station and ALDI on West Pensacola. FSU identifies further options along the Heritage Grove bus route. |
| Evidence of money spent | More than $173,000 in dining-card redemptions at participating local businesses in 2025–26. | One junior reported spending $12 a visit, two to four times weekly, in November 2026. Another described regular pantry visits. |

## Buying the same groceries

| Store-page offer, November 29 | Grinnell #647, Industrial Ave | Tallahassee #1408, W Tennessee St |
|---|---:|---:|
| Great Value large white eggs, 18 | $2.47 | $2.47 |
| Maruchan chicken ramen, twelve 3-oz packets | $3.98 | $3.98 |
| Bar-S Classic Franks, 12 oz | $1.00 | $1.00 |
| Hass avocado, one | $0.73 | $0.73 |
| **Sum of those offers** | **$8.18** | **$8.18** |

These are four fixed quantities displayed by the same retailer. A shared online catalogue could explain the match. Neither a store visit nor a location-confirmed checkout was observed. The profile also records independent merchants and a separately labelled delivery channel. [Grinnell offers](https://www.walmart.com/store/647-grinnell-ia/shopping-services) · [Tallahassee offers](https://www.walmart.com/store/1408-tallahassee-fl/shopping-services)

## Sampling and geography

The two campuses were selected from the ten-institution history-major intake in [syllabus PR 43](https://github.com/bl4ckb4ll/syllabus/pull/43). The [pinned cohort inventory](https://github.com/bl4ckb4ll/syllabus/blob/b9a2d9898ce334125070de88b9cb419934d8e7bc/planning/2026-11-28-history-majors/README.md) and place-level course sources establish the campus. Enrollment in those courses had no bearing on enrollment-wide housing and aid figures.

* **Housing.** Grinnell has four distinct private addresses: two priced whole houses, one priced private room, and one student-marketed house with two unpriced apartments. Tallahassee has five priced properties: three whole houses, one current individual-contract development, and a second student development with a dated August offer. Some ads quote future school years. Count one address across syndication. Photos add no addresses to the price sample. No signed private leases were obtained.
* **Food.** Three Grinnell restaurants and four Tallahassee restaurants supply the menu observations. Capture branch, portion, ordering channel and any time restriction. Include a breakfast/counter option and a sit-down or whole-pie option. Online ordering partners can differ from the register. The reported examples are selected dishes. Posted door rates cover admission, irrespective of what gets put on the tray. Menus list scheduled offerings and substitutions can occur.
* **Geography.** The Grinnell search covers city addresses and the campus dining area around the Joe Rosenfield Center. In Tallahassee the restaurant and rental searches target the main-campus area around the Suwannee Room and nearby corridors, with advertised student developments and grocery locations beyond campus included explicitly. The sampling frame is named publishers, branches and street addresses. No campus-radius census or independent pedestrian time measurement was completed. A seller's proximity description is attributed to the seller.
* **Coverage.** Public availability, English-language search, weekday/holiday differences and advertisements marketed to students shape these examples. Informal roommate agreements, referrals, unadvertised cheap rooms, discounts, aid, actual occupancy and out-of-pocket totals are largely unobserved. Neither a housing mode nor a citywide restaurant median can be estimated here. Review the separate actual-spending accounts and campus-wide statistics for their named populations.
* **Background.** IPEDS 2025 feedback reports supply the 2023–24 Pell percentages for degree/certificate-seeking undergraduates. The Opportunity Insights study separately estimates parental household income, primarily for the 1980–82 birth cohorts (1983–84 used to fill gaps). It averages pretax household income over the years the child was aged 15–19, in 2015 dollars. FSU institution-level reports may aggregate enrollment beyond the Tallahassee course and neighborhood. Neither source measures present-day family net worth.

## How to repeat the collection

1. Freeze the two identities first: institution and physical campus. Note the observation date and the local time zone (America/Chicago for Grinnell, America/New_York for Tallahassee). Pin curriculum evidence separately. Choose a source roster covering university housing and dining, local property managers and classified listings, independent restaurants, grocery stores, reports of spending and population surveys. Save the search phrases and selection decisions in [searches.tsv](searches.tsv).
2. For each distinct address or branch, request the exact URL in [sources.tsv](sources.tsv). Follow the recorded section, menu item, date, PDF page, workbook cell or field. Read the underlying price basis. For date-driven menus request the same service date and meal and select the matching day inside the returned week. Rotate to a **new dated directory** on refresh, with new IDs in the root index. Preserve expired offers and mark their current status.
3. The [HTTP receipts](http-receipts.tsv) give the method, UTC time, final URL, response status, media type, byte length and SHA-256 from an independent direct retrieval in this pass. A response hash identifies those bytes only. A 200 can be a rotating page, app shell or challenge. [Extraction inputs](extraction-inputs.tsv) identify additional exact representations used to read selected tables, menus and documents. A later HTTP error can coexist with an earlier readable observation. See each source's locator and evidence note. Search previews alone remain leads unless separately corroborated or specifically labelled as a historical index extract.
4. Retain short factual extracts and per-image licenses in the repository. [Menu items](menu-items.tsv) retain the calendar day, station and numeric item ID from the rolling GrinEats responses. [IPEDS figure 12](ipeds-figure-12.tsv) retains award categories and [parent-income.tsv](parent-income.tsv) retains the matching rows of the historical table. Commercial listing photos stay with the advertiser. The two reproduced dorm photos have original and derivative hashes and licenses in [photo-credits.json](photo-credits.json). Images of a model, virtually staged listing, photographed room or dated exterior must say which it is.
5. Keep financial roles explicit. In [facts.tsv](facts.tsv), value, unit, comparison operator and basis are separate fields. An empty value means unpublished or qualitative. A policy that makes a plan optional has no assigned meal budget. Divide whole-house base rent only in explicit occupant scenarios; keep fee, deposit, utilities, contract period and furniture terms in the detail. Leave the total blank when any required term is unknown. A minimum or lower bound retains its operator. Dollar-valued parental income, aid estimates and aggregate redemptions have separate kinds and do not enter the root price column.
6. Add a dated row for a correction and reference the earlier ID in its detail. Apply the repository statuses: verified for a checked claim with its date and scope, stale for an earlier offer lacking present availability, lead for an unresolved item, disputed for incompatible claims about the same term and basis. The GrinEats records are an independently served mirror. The dated October Seminole Café menu is a historical indexed rendering, and the FSU plan catalogue yielded no current optional-plan price.

### Offline checks and live replay

From the repository root run `python3 evidence/2026-11-29/check.py`. It checks file hashes, source and root-index joins, period arithmetic, grocery quantities, population shares and the distinct units in the ledger. From the same directory, `sha256sum -c SHA256SUMS` also works when run inside the dated evidence folder.

For a live recheck use the full URL in sources.tsv. The project’s [ICU GET workflow](https://github.com/dilapidated-shed/icu/blob/468355b780d17f9b0838c8ac975962596811c484/.github/workflows/idric-end-to-end.yml#L147-L169) demonstrates the byte-preserving command below. Run it from an existing built ICU checkout and keep the downloaded body outside this dated evidence directory.

```
./build/exec/icu get 'https://www.grinnell.edu/campus-life/campus-living/dining/plans-pricing' > /tmp/grinnell-plans.html
```

Then run `python3 evidence/2026-11-29/check.py --body gh-plans /tmp/grinnell-plans.html` from college-town. A changed digest prompts a new inspection at the saved locator. The recorded independent HTTP captures used a public GET client with identity encoding. The ICU example specifies the supported replay path; the checks delivered here ran on the captured data.

The [rental terms](rental-terms.tsv) show both unpriced units at 1120 Broad Street separately. Blank fields indicate terms not supplied. Across the two profiles this packet contains 112 observations attached to 67 distinct source URLs and 22 search and selection records. [Grinnell profile](../../places/grinnell.md) · [Tallahassee profile](../../places/tallahassee.md)
