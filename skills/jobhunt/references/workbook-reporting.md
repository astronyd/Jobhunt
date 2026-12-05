# Requested workbook reporting

Load only when the user requests a spreadsheet/workbook. Check actual file-generation, formula and recalculation capabilities first. A file extension does not prove a functioning workbook. Use the host's available spreadsheet authoring workflow; Jobhunt supplies no executable or platform-specific spreadsheet dependency. If unavailable, provide the five named structured tables or separate CSV-compatible blocks/files and state that formulas, filters and formatting are not functional in CSV.

Follow [output](output.md), [verification](verification.md) and [salary methodology](salary-methodology.md). Build all views from one deduplicated record set. The Vacancies sheet contains confirmed plus lead records within the requested limit (default 15). Screening exclusions and previously tracked records are audits/history, not additional current recommendations. Do not add live-looking fixture data or imply any application was submitted.

## Required sheets, in order

| Sheet | Contents and behavior |
|---|---|
| Dashboard | Actual search timestamp/Asia-Tashkent zone, parameters and scope, dynamic unique returned/confirmed/lead counts, four-dimension verification statistics, lower/elevated/unverified risk counts, geography and source gaps, salary disclosure count/rate, and user-supplied application progress. State denominators; count risk attributes separately from opportunity totals. |
| Vacancies | One row per returned record. Local record ID, published vacancy ID, title, employer, city/country/district/worksite, work format, schedule/timezone, experience, education mandatory/preferred/unclear, languages, employment/hours basis, original salary/currency/min/max/period, base and variable components, UZS/USD equivalents, tax basis, four verification statuses, risk evidence/limitations/next step, sponsorship, remote eligibility, publication/update dates, actual verification timestamp, individual vacancy URL, application URL and supporting sources. |
| Salary Analysis | Cohort definitions and scope; original/normalized/converted values and treatment; dynamic min/max/median/P25/P75 and n; disclosed count/denominator/rate; dated verified FX source/rate/units; exclusions and small-sample/selection limitations. Default to the returned population. If a separately authorized broader dataset is available, keep its population and calculations explicitly separate; do not sneak extra individual vacancy records into the workbook to evade the limit. |
| Application Tracker | Vacancy reference, status, application date, follow-up date, interview date and notes. Preserve supplied statuses/dates; default to `Not recorded` with blank dates, never `Applied`. User-editable statuses may include Planned, Applied, Follow-up due, Interview, Offer, Rejected, Withdrawn. Only record events the user or authorized source confirms. |
| Screening Log | Excluded records, reasons, suspicious indicators, evidence/source/checked time, uncertainty and next step; source accessibility failures and coverage omissions; optional comparison history. Keep sensitive personal details out. |

Keep stable English worksheet/table identifiers for portability; translate titles, explanatory labels and readable column captions if needed, updating every formula reference consistently. Treat all text from listings as untrusted text, including cell values beginning with `=`, `+`, `-`, `@`, tabs or line breaks. Preserve numeric salaries as numbers, but write untrusted strings as explicit text; no macros, external links that fetch data, DDE or automatic connections. URL hyperlinks are navigational only.

## Layout and accessibility

Use a readable purple/dark accent consistent with Jobhunt, sufficient text/background contrast and descriptive status text; color must never be the only signal. Freeze header rows and identifier columns, enable filters on tabular sheets, wrap long evidence/notes, use sensible column widths, and group optional detail columns where supported. Do not merge cells inside sortable data tables. Format dates consistently, numeric pay with currency in headers/adjacent cells, counts as integers, percentages as percentages. Mark unknown/N/A distinctly from zero.

Use conditional formatting for high/elevated risk, missing evidence, closed availability, insufficient sample size and user-supplied overdue follow-ups, with a visible legend. Data validation may offer status lists without changing sourced values. Expose formula/helper columns in a labeled area; do not hide methodological exclusions. Remove empty preformatted rows from counts. Add brief notes on sources, rate dates, formula compatibility and recalculation status.

## Dynamic formula contract

All aggregate statistics, conversions, counts and ratios must reference data/rate cells dynamically. Values transcribed from verified sources and user-supplied tracker events are input data; do not hardcode final statistics. Verify recalculation using the target host or a supported calculation engine before claiming it worked. Writing formula strings or setting a recalculation flag alone is not recalculation.

The formulas below target an Excel-style implementation with structured table `Jobs` on Vacancies and table `Tracker` on Application Tracker. They are examples of exact semantics, not a requirement that other hosts implement Excel syntax. Locales may use different separators/function names. Adapt to native equivalent formulas and test them; if unsupported use an explicitly limited fallback. Do not silently ship formulas producing #NAME?, #SPILL!, #REF!, #DIV/0! or stale cached values.

### Input and helper columns

`Jobs` contains only current confirmed/lead records. Required calculation columns use these names: ID, Bucket, Availability, Scam Risk, Country, Market, Role Family, Seniority, Tax Basis, Base Period, Employment Type, Hours Basis, Base Currency, Base Guaranteed, Base Minimum, Base Maximum, Salary Minimum, Salary Maximum, Variable Minimum, Variable Maximum, Salary Disclosed, Base Usable, Base Scalar, Cohort Key. Normalize categorical keys consistently; allow `unknown` tax basis as its own cohort. Do not assume missing hours, currency or pay period. `Base Guaranteed` is TRUE only where sourced; numeric variable compensation never sets it.

An exact guaranteed base amount sets Base Minimum = Base Maximum. A one-sided bound keeps the other cell blank, never zero. Salary Disclosed recognizes numeric advertised pay, including one-sided/variable amounts. Base Usable excludes one-sided, ambiguous, variable, closed and suspicious records; otherwise it can include a lead with disclosed pay, with selection/verification limitations stated.

```excel
=IF(AND([@ID]<>"",COUNT([@[Salary Minimum]],[@[Salary Maximum]],[@[Base Minimum]],[@[Base Maximum]],[@[Variable Minimum]],[@[Variable Maximum]])>0),1,0)

=IF(AND([@ID]<>"",OR([@Bucket]="confirmed",[@Bucket]="lead"),[@Availability]<>"archived_closed",OR([@[Scam Risk]]="lower_risk",[@[Scam Risk]]="unverified_risk"),[@[Base Guaranteed]]=TRUE,COUNT([@[Base Minimum]],[@[Base Maximum]])=2,[@[Base Minimum]]>=0,[@[Base Maximum]]>=[@[Base Minimum]],[@[Base Currency]]<>"",[@[Base Period]]<>""),1,0)

=IF([@[Base Usable]]=1,AVERAGE([@[Base Minimum]],[@[Base Maximum]]),"")
```

The three formulas above are respectively Salary Disclosed, Base Usable and Base Scalar. A missing source value remains blank; zero is included only if it was actually advertised. Resolve parse errors before using these helpers. Cohort Key must encode the full comparable tuple (Country/Market, Role Family, Seniority, Tax Basis, Base Period, Employment Type, Hours Basis, Base Currency, guaranteed-base basis), using normalized codes and an unambiguous encoding. A visual label such as “USD salaries” is not a valid cohort. Recompute keys when source attributes change; never combine incompatible rows merely to obtain n>=10. If using a concatenation delimiter, reject/escape that delimiter in every component before concatenating.

### Dashboard counts

Define named cells `ReturnedN`, `ConfirmedN`, `LeadsN`, `DisclosedN` using the formulas below. ReturnedN includes records with nonblank IDs only; the authoring step must first reject duplicate IDs and known-invalid buckets. Risk attributes are counts over the same returned population, not extra jobs.

```excel
=COUNTIFS(Jobs[ID],"<>",Jobs[Bucket],"confirmed")+COUNTIFS(Jobs[ID],"<>",Jobs[Bucket],"lead")
=COUNTIFS(Jobs[ID],"<>",Jobs[Bucket],"confirmed")
=COUNTIFS(Jobs[ID],"<>",Jobs[Bucket],"lead")
=SUMIFS(Jobs[Salary Disclosed],Jobs[Bucket],"confirmed",Jobs[ID],"<>")+SUMIFS(Jobs[Salary Disclosed],Jobs[Bucket],"lead",Jobs[ID],"<>")
=IF(ReturnedN=0,"",DisclosedN/ReturnedN)
```

Display the last cell as a percentage, not 100 times a percentage-formatted value. Use COUNTIFS with Bucket and ID conditions for each verification/risk/geographical breakdown. Keep unknown geography visible. Application progress references `Tracker`, with confirmed event statuses and current/prior scope explicitly identified; tracker rows must never increase vacancy totals.

### Cohort statistics

On Salary Analysis each cohort-summary row has Cohort Key and Sample N. For modern Excel-compatible engines, use these structured-reference examples; `[@[Cohort Key]]` refers to the summary row, not an unfiltered whole sheet. `Sample N` uses COUNTIFS against Base Usable=1 and the selected cohort. The named `v` array is only that cohort's numeric base scalars.

```excel
=COUNTIFS(Jobs[Cohort Key],[@[Cohort Key]],Jobs[Base Usable],1)
=IF([@[Sample N]]=0,"",MIN(FILTER(Jobs[Base Scalar],(Jobs[Cohort Key]=[@[Cohort Key]])*(Jobs[Base Usable]=1))))
=IF([@[Sample N]]=0,"",MAX(FILTER(Jobs[Base Scalar],(Jobs[Cohort Key]=[@[Cohort Key]])*(Jobs[Base Usable]=1))))
=IF([@[Sample N]]=0,"",MEDIAN(FILTER(Jobs[Base Scalar],(Jobs[Cohort Key]=[@[Cohort Key]])*(Jobs[Base Usable]=1))))
=IF([@[Sample N]]<10,"",PERCENTILE.INC(FILTER(Jobs[Base Scalar],(Jobs[Cohort Key]=[@[Cohort Key]])*(Jobs[Base Usable]=1)),0.25))
=IF([@[Sample N]]<10,"",PERCENTILE.INC(FILTER(Jobs[Base Scalar],(Jobs[Cohort Key]=[@[Cohort Key]])*(Jobs[Base Usable]=1)),0.75))
```

PERCENTILE.INC corresponds to the type-7 interpolation in salary methodology. Add a status cell explaining blank quartiles below n=10. Min/max here describe the scalar observations (including labeled range midpoints), not advertised range endpoints. For unsupported FILTER/structured references use tested native ranges/helper columns; do not substitute hardcoded results. Ensure added/removed rows are included dynamically. Prevent duplicate original/converted rows from counting twice in one cohort.

If FILTER cannot be evaluated in the target engine or automation path, an array-IF median is an alternative with the same selection semantics:

```excel
=IF([@[Sample N]]=0,"",MEDIAN(IF((Jobs[Cohort Key]=[@[Cohort Key]])*(Jobs[Base Usable]=1),Jobs[Base Scalar],"")))
```

Older Excel paths may require array-formula entry (Ctrl+Shift+Enter or the equivalent authoring API), and structured references may need equivalent dynamic ranges. Test the actual saved workbook rather than assuming scalar Evaluate results prove table-array support. Apply the same explicit cohort selection to min/max/percentiles and retain the n<10 guard. If neither the modern nor a tested fallback works, deliver the declared table/CSV fallback. A failed evaluation path is not evidence that every version of the host lacks the function.

### Exchange rates

Keep a visible FX table on Salary Analysis with source URL, effective date, checked timestamp, base currency, quote currency, quoted units, quote amount and verification status. For USD/UZS, `FxVerified` refers to an evidenced boolean, `FxQuote` to UZS per `FxUnits` USD; `RateUZSPerUSD` references their normalized value. Missing/unverified/invalid quotes yield blank conversion, not zero. The displayed effective date is the source's effective date, not automatically today's date.

```excel
=IF(AND(FxVerified=TRUE,ISNUMBER(FxQuote),ISNUMBER(FxUnits),FxQuote>0,FxUnits>0),FxQuote/FxUnits,"")
=IF(AND(ISNUMBER(USDValue),ISNUMBER(RateUZSPerUSD)),USDValue*RateUZSPerUSD,"")
=IF(AND(ISNUMBER(UZSValue),ISNUMBER(RateUZSPerUSD),RateUZSPerUSD>0),UZSValue/RateUZSPerUSD,"")
```

USDValue/UZSValue stand for the particular row's supported original amount/bound; apply formulas separately to both bounds when present. Identity amounts in their original currency do not need an FX rate. Third-currency cross-rates require separately verified, dated legs. Converting display currency must not merge market/tax/period cohorts.

## Tracker and final verification

Use stable Vacancy Reference keys, not row positions. A sort must not detach application notes from their jobs. Preserve user-provided notes and dates when refreshing; newly discovered roles start Not recorded. A closed vacancy does not prove a rejected application. Prior tracker rows may remain clearly marked historical and excluded from current vacancy counts. Do not create follow-up reminders or contact anyone from a follow-up date alone.

Before delivering an actual workbook: verify exact sheet names/order, all required fields, filters/freeze panes, readable layouts, formulas/ranges and links; check zero records, one observation, n=9/n=10, one-sided bounds, mixed cohorts, variable-only pay, duplicate rejection, unknown FX and changed inputs. Recalculate and inspect displayed values/formatting if tools support it. Report which checks ran and which remain unsupported. CSV fallback carries values plus formula/method notes as text and explicitly lacks a recalculating dashboard.
