# Installation and usage

Download the platform ZIP from the repository release and verify it against SHA256SUMS.txt. Extract the single jobhunt folder. Files are UTF-8 with LF line endings; hashes cover actual distributed bytes.

## ChatGPT
Use Jobhunt-v1.0.1-ChatGPT.zip with a supported skills/plugin import workflow where your account provides one. There is no universal ChatGPT ZIP upload facility assumed here. If unavailable, provide SKILL.md and references as session/project context and disclose tool limitations. This repository is not a Plugin Directory listing.

## Codex
Use the ChatGPT package as a local plugin through the host's supported local-plugin setup. Alternatively, copy skills/jobhunt into the project's .agents/skills/jobhunt folder where skill discovery is supported. Keep all references together and verify discovery before use.

## Claude and Claude Code
Upload Jobhunt-v1.0.1-Claude.zip through custom skill settings where supported. For Claude Code, extract jobhunt into .claude/skills/ in the project or user configuration directory. Retain SKILL.md and its sibling references folder.

## Gemini
Extract Jobhunt-v1.0.1-Gemini.zip. Paste GEM_INSTRUCTIONS.txt into a Gem's instructions and attach JOBHUNT_REFERENCE.txt as knowledge where supported. Test retrieval of named sections. This is a manual bundle, not a native Gem installer. Never silently truncate instructions when account limits intervene.

## First use
Ask: “Find customer support jobs in Tashkent and remote roles accepting workers in Uzbekistan.” Specify occupations, cities, languages and hard requirements. Uzbek and Russian requests are supported. Ask explicitly for a workbook when needed. Verify that the host can read references and browse; a generic career page must remain an unverified lead.

Host subscriptions, permissions, browsing, clocks, spreadsheets and persistence vary. No automatic applications, recruiter contact, payments or scheduling are enabled. Full host runtime behavior and complete workbooks have not been tested; no scam-detection, employment or visa guarantee is offered.
