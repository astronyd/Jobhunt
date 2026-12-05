# Four independent verification dimensions

Use these exact machine values and English meanings; translate display labels into the user's language without merging states. Do not infer one dimension from another. A real company can have an unverified or impersonated vacancy; an inspected open advertisement can still have elevated fraud risk.

## A. Employer identity

| Machine value | Display label | Required evidence |
|---|---|---|
| independently_corroborated | Independently corroborated | Match the named entity to a company website independently located outside the advertisement, government registry, reputable business database or other independent attributable information. Record legal/trading-name, location and domain matches and unresolved gaps. A registry proves its recorded facts, not this offer. |
| platform_listed_only | Platform-listed only | Identity is supported only by a job-board profile or platform assertion, including its verified badge. |
| unverified | Unverified | No sufficient identity evidence, missing employer name, inaccessible sources or unresolved ambiguity without a concrete discrepancy. |
| identity_discrepancy | Identity discrepancy detected | Material mismatch in claimed legal identity, domain, registration or address; cite both sides and distinguish trading-name differences from impersonation evidence. |

“Independent” means evidence outside the submitted ad/recruiter assertion, not two syndicated copies. Do not require unavailable registry access to acknowledge an independently established official website; explain the scope of the check.

## B. Vacancy authenticity

| Machine value | Display label | Required evidence |
|---|---|---|
| independently_corroborated | Independently corroborated | The particular role/ID/location is matched on an independently established official employer source or employer-authorized portal, or otherwise corroborated by attributable independent evidence. Link the evidence connecting the source to that employer. |
| original_listing_inspected | Original listing inspected | The full specific original ad was opened and read, but employer authorization or independent role corroboration is not established. This says inspected, not authentic. |
| search_result_only | Search-result evidence only | Only a snippet/indexed result is available; no full individual original listing inspected. |
| unverified | Unverified | No individual evidence, only a generic page, or an unsupported recruiter assertion. |
| contradictory_evidence | Contradictory evidence | Material conflict concerning the role's origin, employer, ID or terms. Record both sources; do not silently choose the attractive version. |

An official career page with a unique identifiable role can corroborate that role once the employer/source connection is established. A generic career page cannot. A closed official job can retain corroborated authenticity while availability is closed.

## C. Vacancy availability

| Machine value | Display label | Required evidence |
|---|---|---|
| confirmed_open | Confirmed open at time of inspection | A currently inspected, individually identifiable official or demonstrably authorized listing explicitly accepts applications or has an active role-specific application route, with no current closed notice, expired deadline or unresolved contrary evidence. A stale Apply button alone is insufficient. Do not submit a form to test it. |
| advertised_open | Advertised as open but not independently confirmed | A third-party ad or snippet says active, but its present open status cannot be corroborated through the employer/authorized source. |
| unclear | Status unclear | An accessible listing gives no reliable status, or current sources disagree. Explain which evidence is missing/conflicting. |
| archived_closed | Archived or closed | Explicit closed/archived/filled notice or a passed stated deadline, unless a newer authoritative reopening/extension resolves it. A stale syndicated ad does not override current official closure. |
| inaccessible | Inaccessible | No sufficiently current accessible source establishes the opportunity's status because inspection failed. Record access error; 404, removal, CAPTCHA or login alone does not prove closure. |

Store source-specific access failures separately. If the original board is blocked but an authorized employer listing independently confirms the same role open, availability can be confirmed_open; keep the board access limitation. If only a snippet advertises it as open, use advertised_open and record the blocked inspection. Unknown status is not a closed job.

Record actual `checked_at` as ISO 8601 with `+05:00`, `timezone: Asia/Tashkent`, source and observation. Keep publication, update and access timestamps separate. An older listing can remain active; a newly indexed page is not a newly posted job. Do not invent time precision: if no actual clock/time is available, store null plus observed date/precision and disclose that the time was unavailable. Such an opportunity cannot pass the timestamp-dependent confirmed-results gate until rechecked.

## D. Recruitment fraud risk

Use [screening](screening.md): lower_risk / unverified_risk / elevated_risk / high_risk. Each state needs its evidence basis and limitations. Never infer Lower risk from the first three dimensions alone; inspect the recruitment channel and payment/data claims too.

## Evidence and direct links

Each dimension has `status`, `evidence[]`, `limitations[]` and `next_verification_step`. Each evidence record includes `claim`, `observation`, `source_url` or named user-supplied source, `checked_at`, and `limitations`. Significant risk findings also contain `indicator` and `recommended_step`.

Retain `original_listing_url`, `official_career_url`, `corroborating_urls`, `vacancy_id`, `publication_date`, `last_verified_at` and `application_url` where evidenced. Vacancy ID is a published employer/platform ID, not a locally invented record ID. A direct URL is sufficient to identify a role without a published ID; an official role collection is sufficient only if a unique vacancy identifier and its exact entry were actually inspected. A bare generic collection URL is insufficient. Never invent deep links, fragment anchors or URL parameters.

Link types: `individual_vacancy`, `official_entry_with_id`, `authorized_advertisement`, `generic`, `unknown`. Inspect destinations and distinguish an individual vacancy source from a generic application portal. A known vacancy can have no public application URL; mark application_url unknown instead of inventing one. For an unverified lead, a generic link must be labeled as a discovery link, never a direct vacancy/application link.

## Confirmation gate and routing

Use disjoint result buckets: `confirmed`, `lead`, `excluded`.

1. Exclude archived/closed opportunities, known hard-constraint failures and High risk offers from recommendations. Do not label excluded examples as valid vacancies. Their dimensions remain visible in the audit record.
2. A confirmed result requires an identifiable individual source; independently corroborated vacancy authenticity; confirmed_open availability; an actual last inspection timestamp; no identity discrepancy; and no unresolved hard eligibility condition. Risk must be Lower risk or Unverified risk, never Elevated/High. Unverified risk can coexist with a confirmed active vacancy if the missing screening checks are explained; it is not an endorsement of recruiter safety.
3. All other potentially relevant opportunities are leads, clearly labeled with the missing confirmation. Elevated risk remains a cautionary lead only if useful and accompanied by evidence and a hold/verify step; never recommend proceeding before resolution. Contradictory authenticity or identity discrepancies cannot pass the confirmed gate.
4. A generic page is a lead regardless of employer reputation. Do not invent a role title or pay from a company hiring generally; call it an employer hiring lead with unknown vacancy fields.
5. Deduplicate before routing/counting. `returned = confirmed + leads <= requested_limit` (default 15). Exclusions do not consume that valid-result limit but must stay a concise audit, not a second job list. Never relax constraints to fill the limit. Prefer fewer well-supported matches.

Fraud-risk totals are attributes within the returned population, not additional opportunities to add to it. State denominators and scope. Do not claim all available jobs were searched.
