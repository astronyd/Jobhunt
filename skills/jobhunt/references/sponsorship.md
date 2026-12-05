# Role-specific sponsorship verification

Evaluate the actual vacancy, candidate constraints and current official immigration rules separately. Preserve all eight destinations: United States, Germany, Japan, United Kingdom (including England), France, Canada, Australia and New Zealand. Use the authority table in [sources and eligibility](sources-and-eligibility.md); do not assume every country has a UK-style sponsor register.

| Machine value | Display label | Evidence required |
|---|---|---|
| explicit_sponsorship | Explicit employer-sponsored employment | An independently attributable employer/authorized recruitment source explicitly offers sponsorship for this role and the described candidate category. Record route, limits and conditions; a keyword/tag alone is insufficient. |
| potential_sponsorship | Potential sponsorship requiring confirmation | Role-specific consideration or conditional support (“may sponsor”, case-by-case, eligibility not resolved), not a definite offer. |
| relocation_only | Relocation assistance only | Moving assistance is stated but no role-specific sponsorship commitment is evidenced. This does not prove sponsorship is unavailable; state that it remains unconfirmed. |
| existing_authorization_required | Existing work authorization required | The role requires existing rights to work and offers no compatible sponsorship commitment for the candidate being considered. Preserve any explicit no-sponsorship statement too. |
| no_sponsorship | No sponsorship | Explicit role-level refusal to sponsor, without a more specific applicable existing-authorization classification. |
| unknown | Sponsorship status unknown | No attributable role-level evidence; generic international hiring, board tags or historical petitions are insufficient. |

For local jobs where sponsorship is irrelevant, use `applicable: false`, `status: null`; do not infer no_sponsorship from silence. Preserve `relocation_assistance`, `existing_authorization_required`, `explicit_no_sponsorship` and `conditions` as separate facts because multiple facts can coexist. If sources conflict, resolve by current authoritative role/candidate-category evidence; otherwise unknown with a conflict note, never choose the most favorable claim. A specific “no sponsorship for this role” overrides a company's general sponsorship statement. An explicit current refusal takes precedence over relocation benefits.

For a sponsorship-required search, only explicit_sponsorship with applicable conditions supported can pass the sponsorship gate. Unresolved conditional support is a lead. Known work-authorization failures or explicit no sponsorship are exclusions for that request. Relocation-only/unknown can be separately labeled leads if useful, never confirmed sponsored jobs.

Before explaining an immigration route, verify current official government guidance, page date/currentness and access timestamp. Check employer authorization/register entries or recruitment licensing where applicable, using the exact legal entity and current scope. Do not treat registration, accreditation, historic petitions, an agency badge or a labor-market approval as a job offer or visa guarantee. If sources are blocked, identify what cannot be verified and do not supply legal thresholds/fees from memory. Never guarantee a visa, permanent residency or employment, nor present an immigration intermediary's promise as an official decision.

## US EB-3: classification is an additional evidence field

Use `eb3_classification`: `skilled_worker`, `professional`, `other_worker` or `unknown` only when EB-3 is relevant; otherwise null. Retain employer claim, underlying role requirements, official source and the distinction between an advertised category and an adjudicated classification. Do not infer EB-3 from “sponsorship available”, and do not infer a specific classification from a job title alone.

Official descriptions distinguish Skilled Workers (roles requiring at least two years of training/experience), Professionals (qualifying degree/professional requirements), and Other Workers (roles requiring less than two years of training/experience); applicable permanent/nonseasonal and other conditions must be checked from current official guidance. A candidate's experience alone does not establish the role's category. Recheck these descriptions at use time rather than treating this summary as legal eligibility advice. [U.S. Department of State employment-based immigrant visas](https://travel.state.gov/content/travel/en/us-visas/immigrate/employment-based-immigrant-visas.html).

For explicit EB-3 evidence, identify the actual sponsoring employer and role, exact sponsorship statement, any supported classification and conditions, and the current official pathway source. For an intermediary's “guaranteed EB-3 job/green card” claim without corroborated employer/role evidence, keep sponsorship unknown and screen the guarantee/payment claims separately. Do not upgrade it merely because EB-3 exists as a pathway. Recruitment fees and who may pay them require current route/jurisdiction-specific verification, not blanket assumptions.
