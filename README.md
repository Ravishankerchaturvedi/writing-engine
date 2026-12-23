# writing-engine

[![tests](https://github.com/Ravishankerchaturvedi/writing-engine/actions/workflows/tests.yml/badge.svg)](https://github.com/Ravishankerchaturvedi/writing-engine/actions/workflows/tests.yml)
![python](https://img.shields.io/badge/python-3.10%2B-blue)
![license](https://img.shields.io/badge/license-MIT-green)
![dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

**Turn a bounded research brief and a reusable voice file into a reviewable, source-aware draft.**

Part #11 of the Influence Engine parts series (Make step).

## Problem

Drafts often lose the connection between a claim, its evidence and the style
constraints an editor asked for. `writing-engine` keeps those inputs explicit,
produces deterministic copy, and returns the source URLs alongside the result.

## Install

```bash
pip install git+https://github.com/Ravishankerchaturvedi/writing-engine
```

Use it as a Hermes Agent skill:

```bash
hermes skills install https://raw.githubusercontent.com/Ravishankerchaturvedi/writing-engine/main/skills/writing-engine/SKILL.md
```

## Quickstart

Create `brief.json` with `topic`, `audience`, `claim`, an `evidence` list of
`point` and `source`, and an optional `action`. Create `voice.json` with
`name`, `tone`, `rhythm`, and optional `preferred_words` and `avoid` lists.

```bash
writing-engine examples/python-software-foundation.json --json
```

Real output from the public Python Software Foundation fixture, run on 2026-12-23:

```json
{
  "status": "ok",
  "voice": "maintainer-note",
  "topic": "sustainable open-source stewardship",
  "draft": "maintainers do not need more noise about sustainable open-source stewardship. clear governance and funding conversations help useful projects endure. the foundation publishes a public mission for the Python community. its public pages explain membership and sponsorship paths. Start with one transparent support path this quarter.",
  "voice_applied": {
    "tone": "calm and practical",
    "rhythm": "short",
    "preferred_words": [
      "maintain",
      "public",
      "useful"
    ],
    "avoid": [
      "guaranteed",
      "revolutionary"
    ]
  },
  "sources": [
    "https://www.python.org/psf/mission/",
    "https://www.python.org/psf/membership/"
  ],
  "checks": {
    "evidence_count": 2,
    "contact_values_included": false,
    "model_called": false
  }
}
```

## How it works

1. Load and validate the two JSON objects.
2. Require at least one evidence point and preserve every source URL.
3. Apply the voice's tone and rhythm to a deterministic draft template.
4. Return the draft, applied constraints, sources and safety checks as JSON.

It never fetches a URL, calls a model, stores contact values or silently fills
missing evidence.

## Use it with AI agents

The CLI is safe to call as a bounded step before an editor review. Exit code
`0` means a draft was created. Exit code `64` means a required file, field or
evidence item is invalid. The JSON `sources` list is the handoff for the agent
to verify before publication.

For separate inputs, pass both files: `writing-engine brief.json voice.json --json`.

```python
from writing_engine import draft_from_files

result = draft_from_files("brief.json", "voice.json")
print(result["draft"])
```

## Public examples

`examples/python-software-foundation.json`, `examples/mozilla-foundation.json`
and `examples/wikimedia-foundation.json` are three real public, non-client
fixtures. They cite public pages and contain no contact values.

## Limits

- This is a deterministic drafting aid, not a fact checker or a language model.
- It does not fetch, authenticate to or evaluate the cited URLs.
- It applies a compact template; an editor should review nuance, claims and tone.
- Voice files should contain style constraints, not private recordings or identifying material.

## About

Built by Ravi Shanker Chaturvedi at RAD Media, Mumbai. writing-engine comes from our work turning sourced research into reviewable drafts; we build AI systems for growing businesses. Questions, bugs or a custom build: open an issue.
