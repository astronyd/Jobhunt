# Reproducible advertised salary statistics

## Define the sample

Track distinct vacancies researched, vacancies disclosing numeric pay, observations eligible for each cohort, and excluded observations with reasons. Deduplicate before calculating. State geography, role/seniority, format, employment basis, collection window and source coverage. A shortlisted convenience sample is not the entire market; do not call its percentiles population estimates. A broader sample may be collected without exceeding the requested displayed-result limit (default 15).

For the returned population, `N = confirmed + leads` after deduplication; `D = unique returned opportunities with numeric advertised pay`, including a one-sided bound or numeric variable pay. `salary_disclosure_percentage = 100 * D / N` when N > 0, otherwise null (not 0%). A generic hiring lead with no individual salary counts in N but not D; say this denominator includes leads. Record disclosed-base and variable-only counts separately, and explain ambiguous-currency/period disclosures. “Negotiable” alone is not numeric disclosure. Unknown pay must not be filled from external estimates.

For a broader salary research sample, give its own N/D/rate and selection criteria, distinct from the returned-population rate. Cohort `sample_n` counts only usable comparable guaranteed-base observations, not all disclosures. Excluded/suspicious/closed records never contribute to a current recommended-market salary sample. Do not combine a broader sample's D with the shortlist's N.

Use comparable cohorts by role/seniority, geography and compensation basis. Keep employee and contractor pay, gross/net/unknown tax basis, hourly/monthly/yearly periods, base/total compensation, full/part time and original currencies separate unless a documented normalization makes them comparable. Currency conversion alone does not make jobs in different markets comparable. Do not blend worldwide salaries into one unexplained “market median”.

## Parse without inventing

- Preserve original text, original currency, salary minimum/maximum, payment period, gross/net/unknown, guaranteed base salary and variable bonuses/commissions separately. Record whether headline bounds describe base, variable, total or unknown compensation. Do not relabel a total-earnings range as guaranteed base. If separate base is disclosed, use only its bounds for base-salary statistics; retain variable terms for context.
- A fixed salary is one observation. A two-sided guaranteed base-pay range contributes its midpoint `(low + high) / 2`, clearly labeled as an advertised-range midpoint proxy, not expected earnings. Count one job once.
- “From X” and “up to Y” are one-sided bounds: exclude from midpoint statistics and report them separately as lower-bound/upper-bound observations. Never replace an open bound with zero or treat it as an exact salary.
- Exclude undisclosed, negotiable, ambiguous-currency/period, commission-only and unquantifiable mixed compensation from central estimates. Missing values are null, not zero. Do not silently add discretionary bonuses, overtime, benefits or advertised “potential” earnings to base pay.
- Annual base salary may be divided by 12 to produce an equivalent monthly figure, explicitly labeled. Guaranteed extra salary payments must be handled from disclosed annual totals. Do not assume weekly hours or days worked; hourly/daily rates stay separate unless the vacancy specifies enough hours to normalize. A rotation/shift payment is not a monthly salary without a supported schedule. Do not infer gross-to-net conversion.
- Check parsing errors/outliers against sources. Retain genuine comparable extremes; exclude incomparable/error entries with an explanation. Never remove high/low observations solely to make a result look plausible.

## Currency

Prefer UZS and USD display and retain original-currency figures. Use a dated official Central Bank of Uzbekistan rate for UZS/USD when accessible, or another named reputable source and explain its basis. Cite the exact rate page and effective date, not just the access date; use the latest available rate for the requested date and identify weekends/holidays. Confirm unit conventions (a published quote may be for multiple currency units).

Store both `uzs_equivalent` and `usd_equivalent` where supported, preserving converted lower/upper bounds and any midpoint proxy. The original UZS or USD amount is an identity amount, not a currency conversion; it needs no FX quote. Keep the other equivalent null if its rate cannot be verified. Each converted value references the rate source URL, effective date, access timestamp, base/quote currencies, quoted unit quantity, rate used and formula. Preserve payment period and tax basis during conversion. With third currencies, record every leg of an explicitly justified cross-rate and use consistent effective dates; otherwise omit the unsupported equivalent.

Reject zero/negative rates, mismatched currency directions/units and unexplained conflicting quotes. Verify the actual authoritative quote, not merely that a plausible number appears in a snippet. A known erroneous or unverified rate must not be used. Document why any older available quote is used; do not describe it as today's rate.

If `1 USD = R UZS`, then `UZS = USD * R` and `USD = UZS / R`. Use one documented date and convention per current comparison; for a historical analysis explain whether contemporaneous rates or a constant reference rate is used. Converted amounts are approximate and not an employer's promised pay currency. If no reliable rate can be retrieved, do not convert. Never combine raw UZS and USD values in a statistic. Round only for display; calculate from full-precision values. Do not infer exchange fees or take-home pay.

## Quantiles

Sort the n eligible scalar observations ascending: `x[0] ... x[n-1]`. Use linear interpolation (Hyndman–Fan type 7):

`h = (n - 1) * p`, `i = floor(h)`, `f = h - i`, `Q(p) = x[i] + f * (x[min(i+1,n-1)] - x[i])`.

- Report **minimum, maximum, median/P50, sample_n, disclosed-salary count and disclosure percentage**, with the population/denominator identified. Minimum and maximum here are the smallest/largest eligible scalar observations, including clearly labeled range-midpoint proxies, not the lowest/highest advertised bounds. If separately showing the advertised-bound envelope, label it separately.
- n = 0: statistics are null. n = 1: minimum/maximum/median equal the lone observation, labeled as one observation; no distribution inference.
- n = 2–9: show descriptive min/max/median and n only; P25/P75 remain null with reason `insufficient_comparable_sample`. Do not present reliable percentiles or market conclusions. Do not merge incompatible cohorts to reach 10.
- n >= 10: report P25/P75 using type 7 as descriptive sample summaries, still not a representative market survey or a guarantee of statistical reliability.
- P10/P90 are optional only at n >= 20; avoid tail conclusions from small samples.
- Calculation fixture only: `[100, 200, ..., 1000]` (n=10) has min=100, max=1000, P25=325, median=550, P75=775. A four-observation sample `[100, 200, 300, 400]` reports min=100, max=400 and median=250, with quartiles suppressed by the reporting rule. Never use fixture numbers as live salary findings.

Use a calculation tool if available, otherwise compute transparently and avoid unwarranted precision. Distinguish advertised salary midpoint percentiles from observed worker salaries. Report a sentence such as: “n=12 comparable monthly gross base-pay observations from 24 unique vacancies, range midpoints used for 7; P25 ..., median ..., P75 ...; collected DATE; shortlist/sample bias applies.” Do not use this example's counts without actual evidence.

When producing a requested spreadsheet, use dynamic formulas referencing the vacancy data/cohort selections and verified exchange-rate cells for conversions, counts, disclosure percentage, min/max, MEDIAN and type-7-compatible PERCENTILE.INC. Guard zero-size populations and suppress quartiles below n=10 in the formulas. Do not paste precomputed statistics as if they will update. If the host cannot create/recalculate formulas, report the limitation and provide a structured table/CSV fallback, not a claimed functional workbook. Load [workbook reporting](workbook-reporting.md) for the five-sheet layout and formula contract.
