# Jobhunt

Free and open-source skills-only job research plugin, **v1.0.1**, maintained by **astronyd** under MIT. Host platforms may impose subscription, installation and usage restrictions.

[Русский](README.ru.md) · [O‘zbekcha](README.uz.md) · [Installation](INSTALL.md)

Derived from [kan1z0rofficial/ai-job-finder-skill](https://github.com/kan1z0rofficial/ai-job-finder-skill), by **kan1z0rofficial**. See [NOTICE](NOTICE.md) for upstream attribution and Jobhunt modifications; no endorsement is implied.

Use Jobhunt to find Uzbekistan or worldwide vacancies, assess an offer or recruiter, check remote eligibility from Uzbekistan, research visa sponsorship, or compare advertised pay. Responses support Uzbek, Russian and English. Confirmed vacancies plus unverified leads share the requested result limit, normally 15; excluded records are an audit, not valid results.

Priority Uzbekistan sources are hh.uz and OLX.uz. Sponsorship research covers the US, Germany, Japan, UK, France, Canada, Australia and New Zealand. Salary summaries use comparable cohorts, median and percentiles, with UZS/USD presentation and dated exchange rates when available.

The plugin uses research and calculation capabilities available in its host. It adds no MCP server, paid API, background service or application submission. Without live browsing it can analyze supplied material but cannot verify current listings. Scam assessments are evidence-based and cannot guarantee safety. Sponsorship and remote eligibility are checked separately.

The same purple/dark icon with a single white J is used in light and dark mode. Source attribution and the MIT license are included in NOTICE.md and LICENSE.

## Reliability changes in 1.0.1

- Independent employer identity, vacancy authenticity, availability and four-level fraud-risk dimensions, with evidence and uncertainty.
- Specific vacancy source/ID and current inspection required for confirmed results; generic career pages remain leads. Verification timestamps use Asia/Tashkent (UTC+5).
- City/occupation/source coverage ledger, multilingual aliases, administrative-boundary checks and explicit hard-requirement versus preference handling.
- Separate sponsorship and remote eligibility status sets, including country exclusions, relocation-only offers and evidence-dependent EB-3 classifications.
- Comparable salary min/max/median, disclosure counts/percentage, verified UZS/USD conversions, type-7 P25/P75 only at n>=10, and formula-based spreadsheet statistics when supported/requested.
- Stable A–F reports with reconciled confirmed/lead/exclusion and risk counts.
- A requested five-sheet workbook contract, dynamic formula examples, safe tracker defaults and table/CSV fallback when unsupported.
- Evidence-based recurring comparisons with namespaced IDs, new/still-active/material-change/closed/uncertain distinctions and no implicit scheduling.

The canonical instructions are [SKILL.md](skills/jobhunt/SKILL.md); detailed rules live in its linked references. No executables, server, keys or extra dependencies are bundled. Development checks outside this directory validate structure, preservation and synthetic response constraints; they do not prove behavior in ChatGPT, Claude or Gemini. See [validation](VALIDATION.md) for executed checks and limitations.

The expanded JSON/CSV contract is labeled schema_version 1.0.1. Old coarse verification statuses cannot be promoted without rechecking evidence. See [output contract](skills/jobhunt/references/output.md).

## Platform use

See [portability](skills/jobhunt/references/portability.md). ChatGPT/Codex use the existing plugin layout; Claude uses a skill folder; Gemini uses manually pasted generated instructions plus a generated reference text file. Shared core/reference files remain identical across generated layouts. Adapters only explain loading/capability limitations. A staged folder or valid ZIP is not evidence that a host imported, retrieved, browsed or recalculated successfully.

No scheduled tasks are created by this update. Repeated searches can compare only previous reports the host actually makes accessible. Application Tracker dates/statuses record user-confirmed events and never trigger applications, contact or reminders.
