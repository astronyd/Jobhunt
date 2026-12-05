# Portable operation and generated distributions

The canonical implementation is SKILL.md plus its reference files. All platform copies are generated from that source and must preserve its meaning, safety boundaries and evidence standards. Packaging adapters describe how to load files; they do not replace Jobhunt's verification rules or grant tools, permissions, storage or network access.

## Host capability check

At use time determine which capabilities are actually available: live search/open-page inspection, current clock, local/knowledge-file reading, calculation, spreadsheet creation/recalculation, prior-report access and scheduling. Do not claim capabilities merely because a host brand normally supports them. Administrative settings, account features and tool permissions can differ.

| Missing capability | Honest fallback |
|---|---|
| Live browsing or a particular source | Analyze user-supplied evidence; mark unverified/currentness unknown. Use accessible legitimate alternatives; do not invent current listings or bypass controls. |
| Actual clock | Keep time null/precision explicit; no invented timestamp or timestamp-dependent confirmation. |
| A required reference file | Read its exact named section in an attached compiled bundle if available; otherwise say which evidence/format check cannot be completed and request the needed text. Do not silently improvise a weaker workflow. |
| Calculation or formula support | Use transparent supported arithmetic or a table/CSV fallback, disclose limits and avoid unsupported precision. |
| Workbook rendering/recalculation | Do not claim a visually checked or recalculated workbook. Prefer a clearly limited file/table over pretending functions work. |
| Prior report access | Current search only; comparison unavailable, not every result newly discovered. |
| Scheduling/persistence | No promise of recurring/background execution or durable memory. |

The shared skill does not require API keys, a server, an executable script, a named tool API, or a specific model. Use the platform's ordinary authorized capabilities. Runtime behavior still requires testing in the actual host; identical instructions do not guarantee identical retrieval or reasoning.

## ChatGPT / Codex plugin

Keep the portable plugin manifest, optional existing compatibility manifest, skills directory, icon, license and attribution together. For an existing installation, use the host-supported update process and preserve its identity. Local distribution generation is not installation. Plugin upload/installation and tool availability must not be inferred from a ZIP existing on disk.

## Claude custom skills and Claude Code

The Claude distribution places the canonical SKILL.md at `jobhunt/SKILL.md`, with sibling `references/` and included license/notice/assets. It is a skill-folder ZIP, not the ChatGPT plugin manifest layout. In Claude's skill upload flow, enable the uploaded skill only when the user has authorized installation; host settings may limit availability. In Claude Code, the same folder can be placed under the user's or project's `.claude/skills/` directory. Do not add platform-specific permission fields or executable hooks to the shared frontmatter.

Layout basis: [Claude custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) and [Claude Code skills](https://code.claude.com/docs/en/skills). Documentation describes supported structures, not a successful import or test of this package.

## Gemini Gems

The Gemini distribution is an instructions-and-reference bundle for manual setup, not a native plugin ZIP installer. Its generated `GEM_INSTRUCTIONS.txt` contains a small loading adapter followed by the canonical SKILL.md body unchanged (YAML metadata is omitted only from the paste target). `JOBHUNT_REFERENCE.txt` compiles the exact canonical reference texts into sections labeled with their original relative paths, plus license/notice. The unchanged raw SKILL.md and references remain in the bundle for traceability.

Paste the generated instructions into the Gem's instruction field and add the reference text as knowledge/context where that account supports file upload; test retrieval of named sections before relying on it. Treat relative links in compiled text as section names, not evidence that the Gem can open a local filesystem path. If upload/retrieval or length limits prevent complete access, do not silently truncate the rules or claim full support. Use supported attachments or provide the missing sections in the conversation and disclose the limitation.

Google documents custom instructions and file context for Gems: [Create custom Gems](https://support.google.com/gemini/answer/15235603?hl=en), [attach files in Gemini](https://support.google.com/gemini/answer/14903178?hl=en). The bundle does not assume automatic SKILL.md discovery or guaranteed tool access. Respect the user’s chosen sharing settings.

## Other compatible agents

Use the canonical skill folder if the agent supports SKILL.md discovery and relative reference loading. Otherwise use the generated instruction body and reference text explicitly, with the same capability checks. Avoid alternate edited copies of the core: make changes at the canonical source, regenerate outputs, and compare byte hashes of shared files. Include the full original MIT license and NOTICE in every distribution.

## Progressive loading map

Use the core workflow first. Load sources/scope for searching; verification and screening for classifying any opportunity; salary methodology for pay analysis; remote/sponsorship only when relevant; output for reports; workbook only on spreadsheet requests; recurrence only for comparisons/reruns/scheduling. This portability reference is for setup/capability issues. On knowledge-file hosts retrieve the named sections as needed; compilation does not imply that the model has read every section.
