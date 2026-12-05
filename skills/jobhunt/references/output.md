# Output contract

## Human-readable response: stable A–F report

Use sections A–F in this order for a job-search or market report on every host. Translate headings into Uzbek/Russian/English while retaining section letters and meanings. Keep empty sections with a truthful explanation; never fabricate jobs or salaries to fill them. For a narrowly scoped screening-only or follow-up question, use a compact relevant subset and state that narrower scope instead of forcing unrelated research.

| Section | English | Uzbek (Latin) | Russian |
|---|---|---|---|
| A | Executive summary | Qisqa xulosa | Краткое резюме |
| B | Confirmed vacancies | Tasdiqlangan vakansiyalar | Подтверждённые вакансии |
| C | Unverified leads | Tasdiqlanmagan ish takliflari | Неподтверждённые предложения |
| D | Salary analysis | Maosh tahlili | Анализ зарплат |
| E | Excluded or suspicious opportunities | Chiqarib tashlangan yoki shubhali takliflar | Исключённые или подозрительные предложения |
| F | Recommendations | Tavsiyalar | Рекомендации |

### A. Executive summary

Include actual search date/time in Asia/Tashkent (UTC+5), parameters/scope, requested limit (default 15), assumptions, and these metrics:

- Total unique opportunities returned = confirmed vacancies + unverified leads after deduplication. Exclusions are not returned opportunities.
- Confirmed active vacancies = B count; unverified leads = C count. Confirmed active is not a safety guarantee.
- Lower-risk and elevated-risk counts within the returned population; include unverified-risk count when useful. These attributes overlap B/C and are not added to the opportunity total. High-risk exclusions are counted separately in E.
- Geographical coverage by primary/secondary city and profession, with source gaps. Distinguish no suitable matches, inaccessible and not searched; never imply exhaustive market coverage.
- Numeric salary-disclosure count/returned denominator/percentage, with base versus variable-only context. Zero denominator means N/A.
- Source accessibility limitations and alternatives actually used, even if other sources produced enough matches.

For a genuinely accessible prior report, show its identifier/date, comparable scope and brief new/still-active/changed/closed/unresolved counts under [recurring comparisons](recurring-searches.md). Otherwise state comparison unavailable; never imply persistent memory.

### B. Confirmed vacancies

Include only records passing [verification gates](verification.md). Suggested columns: `ID | Role / employer | Exact location / format | Pay / period | Remote / sponsorship | Four verification states | Direct vacancy link`.

Put detail in numbered notes if the table would be too wide. Every record must still expose the four independent states, actual verification time, experience/education/language/schedule requirements, original salary and tax basis, individual source/ID, application link if known, official/corroborating sources and material limitations. Application URLs and evidence URLs are different fields. Applicability=false/null is allowed for irrelevant remote/sponsorship checks.

### C. Unverified leads

Use the same stable IDs/fields as B, plus missing evidence and the next verification step. Generic hiring pages are discovery leads without invented role titles, vacancy IDs, salaries or application links. Elevated-risk leads need evidence and a hold-and-verify step, not encouragement to apply/pay. B and C combined respect the requested limit; repeated IDs in notes, exports and tracker views are the same opportunities.

### D. Salary analysis

Separate comparable cohorts by market/role/seniority, employment/hours basis, period, currency, tax basis and base versus variable pay. Give min/max/median, sample_n, disclosure counts/denominator/rate and midpoint treatment. P25/P75 require n>=10; otherwise explain their absence. Include verified FX source, effective date, units, rate and formula for UZS/USD equivalents, or state conversion unavailable. Follow [salary methodology](salary-methodology.md); separate broader research from returned records and disclose selection/access limitations. No usable pay means no statistic, not zero pay.

### E. Excluded or suspicious opportunities

Explain important exclusions concisely: identifier/source if known, reason, evidence, uncertainty and safe next verification step when appropriate. Closed, high-risk and hard-ineligible records are not valid vacancies. Do not use E as another recommendation list to bypass the limit. Record source-wide access failures even without a vacancy. Do not call a real company fraudulent merely because its identity was impersonated.

### F. Recommendations

Prioritize practical next steps by fit, eligibility, verification and fraud risk. Reference existing IDs, resolve missing evidence first, and suggest a few useful filters/title variants. Label additional scope explicitly. With no suitable jobs, give 2–3 alternative queries/filters; never silently substitute neighboring cities or professions. Do not apply, contact recruiters, upload CVs, pay, modify accounts or schedule work automatically.

## Count and export reconciliation

Derive summary, tables, workbook and exports from one deduplicated record set. Do not count each source, alias, currency equivalent, language or output format as another job. Unknown counts stay unavailable, not invented zeros. Check B+C against the total and requested limit. Use [workbook reporting](workbook-reporting.md) only when requested and supported; otherwise provide structured tables or CSV-compatible content with explicit limitations.

Translate user-facing labels, preserving these meanings:

| English | Uzbek (Latin) | Russian |
|---|---|---|
| Lower risk | Xavf darajasi pastroq | Пониженный риск |
| Unverified risk | Xavf darajasi tasdiqlanmagan | Риск не проверен |
| Elevated risk | Xavf darajasi oshgan | Повышенный риск |
| High risk | Yuqori xavf | Высокий риск |
| Salary not disclosed | Maosh ko‘rsatilmagan | Зарплата не указана |
| Sponsorship unclear | Viza homiyligi noaniq | Спонсорство визы не подтверждено |

## JSON / CSV on request

Use stable counts keys: `returned`, `confirmed`, `leads`, `lower_risk`, `unverified_risk`, `elevated_risk`, `excluded`, `excluded_high_risk`, `salary_disclosed`, `salary_disclosure_denominator`, `salary_disclosure_percentage`. Returned/confirmed/leads count unique displayed opportunities only; risk counts use that same population. Excluded counts refer to tracked screening records, not an invented total of the market. `salary_disclosure_denominator = returned` for the main summary; broader sample statistics have their own separately labeled counts. `returned = confirmed + leads`; known empty counts are zero, unknown counts are null. With returned=0 the percentage is null, not zero. Do not add risk attributes, historical comparison records or excluded counts into returned.

In addition to the envelope fields below, include `report_id` (local report identifier, not an employer vacancy ID) and optional `comparison` with prior_report_id, prior_scope, coverage_comparability, method, evidence, limitations and changes. Each change uses stable record IDs and the independent discovery/lifecycle/material-change fields defined in recurring-searches.md. Missing prior access means comparison=null with a limitation, never an invented empty history. These fields claim no persistent storage.

Use a JSON envelope with `schema_version: "1.0.1"`, `search_date`, `search_timestamp`, `timezone: "Asia/Tashkent"`, `requested_limit`, `scope`, `assumptions`, `coverage`, `counts`, `vacancies`, `exclusions`, `salary_summary`, `limitations`. `vacancies` contains only confirmed/lead records and respects the combined requested limit (default 15). Keep machine keys in English and free-text values in the user's chosen language. Use null for unknown scalar values and empty arrays only for known empty collections. Do not output invented placeholder jobs. Explicitly identify this expanded contract for consumers of v1.0.0 exports; old coarse statuses must not be silently treated as independently verified evidence.

Each vacancy has:

- `id` (local stable result ID, distinct from published `vacancy_id`), `bucket` (confirmed / lead; excluded only in exclusions), `title`, `employer`, `country`, `city`, `district_region`, `worksite`, `scope_match`, `work_format`, `employment_basis`, `working_schedule`, `requirements`, `education_requirements`, `languages`. Each relevant requirement has its wording, mandatory/preferred/unclear classification, candidate met/not_met/unknown assessment and evidence.
- `salary`: `original_text`, `currency`, `min`, `max`, `period`, `tax_basis`, `compensation_basis`, `base_salary`, `variable_compensation`, `normalized_amount`, `normalized_currency`, `normalized_period`, `normalization_method`, `uzs_equivalent`, `usd_equivalent`. Base and variable records retain their own bounds/period/conditions where disclosed. Equivalents retain bounds/amount, period, tax basis and conversion evidence (source URL, effective date, access timestamp, currencies, quote units, rate used and formula). Set unsupported normalized/converted values to null.
- `employer_verification`: status independently_corroborated / platform_listed_only / unverified / identity_discrepancy.
- `vacancy_authenticity`: status independently_corroborated / original_listing_inspected / search_result_only / unverified / contradictory_evidence.
- `availability`: status confirmed_open / advertised_open / unclear / archived_closed / inaccessible.
- `screening`: status lower_risk / unverified_risk / elevated_risk / high_risk; also `checks_performed`, `checks_not_completed`, `findings` (indicator, evidence, source, uncertainty, recommended_step).
- All four dimensions include `evidence`, `limitations`, `next_verification_step`; evidence contains claim, observation, source_url or named supplied source, actual checked_at and limitations. Do not expose private contact details. User-supplied assertions are not independently verified facts.
- `remote_eligibility`: applicable, status uzbekistan_explicit / worldwide_explicit / requires_confirmation / uzbekistan_excluded (null if not applicable), eligible_countries, residency_restrictions, work_authorization, timezone_requirements, employment_basis, payment_currency, working_schedule, language_requirements, exclusions, evidence, limitations. See [remote rules](remote-eligibility.md).
- `sponsorship`: applicable, status explicit_sponsorship / potential_sponsorship / relocation_only / existing_authorization_required / no_sponsorship / unknown (null if not applicable), country, route, conditions, relocation_assistance, existing_authorization_required, explicit_no_sponsorship, eb3_classification, evidence, official_route_sources, limitations. See [sponsorship rules](sponsorship.md).
- `freshness`: posted_at, updated_at, deadline, checked_at, time_precision, access_limitations. Availability is the authoritative status field; do not maintain a second conflicting freshness status. Missing actual time stays null with explanation; never invent midnight.
- `source_urls`, `source_type`, `original_listing_url`, `official_career_url`, `corroborating_urls`, `vacancy_id`, `publication_date`, `last_verified_at`, `application_url`. Preserve source-specific dates; keep publication_date and freshness.posted_at consistent if they describe the same source. Source types and individual-source requirements are defined in verification.md.

Each salary cohort records `definition`, `sample_n`, `unique_jobs_examined`, `with_any_salary_n`, `disclosure_denominator_n`, `salary_disclosure_percentage`, `base_disclosed_n`, `variable_only_n`, `excluded_counts`, `currency`, `period`, `tax_basis`, `employment_basis`, `compensation_basis`, `range_midpoint_n`, `minimum`, `maximum`, `p25`, `median`, `p75`, optional `p10`/`p90`, `quantile_method`, `exchange_rate` (source, effective date, units, currency pair, value or null), `percentile_suppression_reason` and `limitations`. State whether counts/rate describe returned opportunities or a broader researched population. Unknown tracked counts are null, not invented totals. Quartiles are null below 10 comparable observations.

v1.0.0 imports: retain original data as historical evidence; do not upgrade `unverified` screening beyond unverified_risk or map `open` to confirmed_open without a fresh check. Legacy conditional sponsorship requires confirmation; legacy worldwide_unconfirmed needs a new inspection before assigning worldwide_explicit. New independent dimensions must be researched, not inferred from the old record. This is an import precaution, not a claim of persistent report access.

For CSV, flatten vacancy fields into dotted column names, retain the same vocabulary and serialize arrays as JSON text in quoted cells. Use UTF-8, a header row, proper CSV quoting and blank cells for nulls. When targeting spreadsheet software, escape formula-leading untrusted text (`=`, `+`, `-`, `@`) and disclose that safety transformation. Numeric salary values remain numeric. Keep summary/coverage metadata separate from vacancy rows, in the response or a separate requested file. Do not create external spreadsheet documents unless requested.
