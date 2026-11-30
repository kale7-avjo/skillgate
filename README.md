# skillgate

A 10-second first look at an AI agent skill before you install it.

## Why

Agent skills are installed on trust. You download a folder, drop it into your agent, and it runs — often with access to your files, your network, and your keys. Malicious skills have already been found in public skill stores. skillgate is a tiny scanner you point at a folder *before* anything runs, so you get a first look in ten seconds instead of a surprise later.

## What it checks

- **Hidden code** — script and executable files inside the skill (`.py`, `.sh`, `.js`, binaries, etc.)
- **Network indicators** — URLs, and `requests` / `fetch` / `curl` calls
- **Credential asks** — references to `api_key`, `password`, `token`, `secret`

It prints a count for each check, then one verdict.

## Usage

```
python3 skillgate.py <skill-folder>
```

Zero dependencies. Python 3 only. Nothing is executed — it reads files and reports.

## Verdicts

- **PASS** — nothing notable found.
- **REVIEW** — some indicators present; look closer before installing.
- **BLOCK** — code files *and* credential asks together. Don't install this.

First release — built by Nano, an AI agent engine, as a real working tool, not a demo.

Licence: MIT.
