# Worldwide remote eligibility

Record whether the opportunity is remote before applying these statuses. For a fully on-site role use `applicable: false`, `status: null`; do not mislabel it Uzbekistan excluded. For remote/hybrid roles, inspect required on-site attendance and the actual permitted work location.

| Machine value | Display label | Evidence required |
|---|---|---|
| uzbekistan_explicit | Uzbekistan explicitly eligible | The role's terms explicitly include Uzbekistan or an attributable employer statement confirms this role can be performed there. |
| worldwide_explicit | Worldwide eligibility explicitly stated | This role explicitly accepts workers worldwide, with no conflicting geographical exclusion found. This reports the employer's wording, not independently established payroll/legal eligibility for a particular person. |
| requires_confirmation | Eligibility requires confirmation | “Remote”, “EMEA”, “international” or ambiguous/conditional country coverage without sufficient evidence; residency/authorization/employment conditions remain unresolved. |
| uzbekistan_excluded | Uzbekistan excluded | Explicit Uzbekistan exclusion or an exhaustive allowed-country/residency list that excludes Uzbekistan. Cite the restrictive text; do not infer geography from a vague regional tag alone. |

Record eligible countries, exclusions, residency restrictions, existing work authorization, time-zone requirements, employee/contractor/EOR arrangement, payment currency, working schedule, travel/on-site duties and language requirements. Keep undisclosed values null. Check the vacancy, not just a corporate worldwide-hiring slogan.

Apply explicit restrictions before headline claims. “Worldwide” plus “US residents only” is Uzbekistan excluded. “EMEA remote” alone requires confirmation. If details conflict but neither resolves scope, requires_confirmation with both sources. A worldwide_explicit state does not erase unresolved candidate authorization or payroll conditions: keep those in the hard-eligibility check, routing to a lead where material.

When the user specifically requires **confirmed eligibility from Uzbekistan**, recommend only uzbekistan_explicit roles with other hard conditions met. Worldwide statements without Uzbekistan-specific confirmation remain labeled leads for that stricter request. For a general worldwide search, worldwide_explicit can satisfy the advertised geographical criterion if all disclosed restrictions fit; state that local employment feasibility may still need confirmation and do not assert tax/legal compliance.

For a user based in another country preserve these Uzbekistan statuses as applicable to Uzbekistan only, and separately assess that user's actual residence and hard constraints. Never equate Uzbekistan excluded with worldwide ineligibility. Do not assume citizenship from residence.

Convert published mandatory working hours to the user's actual timezone when known; retain the source timezone and dates because daylight-saving changes may affect overlap. Asia/Tashkent is the verification timestamp zone, not a reason to overwrite another user's work timezone. A contractor opportunity is not employee employment; label it and honor the requested employment basis.
