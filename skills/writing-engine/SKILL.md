---
name: writing-engine
description: Draft source-aware copy from a bounded research brief and a voice JSON file. Use it when an agent needs a reviewable draft that preserves evidence provenance and explicit style constraints.
version: 0.1.0
author: Ravi Shanker Chaturvedi
license: MIT
platforms: [linux, macos, windows]
tags: [writing, research, voice, provenance, ai-agents]
metadata:
  hermes:
    tags: [Writing, Research, Voice, Provenance, AI-Agents]
---

# writing-engine

Create a deterministic draft from two files: a research brief and a voice
profile. The brief supplies `topic`, `audience`, `claim`, `evidence` (each item
has `point` and `source`) and optionally `action`; the voice supplies `name`,
`tone` and `rhythm`, with optional word preferences.

## Install

```bash
pip install git+https://github.com/Ravishankerchaturvedi/writing-engine
```

For Hermes:

```bash
hermes skills install https://raw.githubusercontent.com/Ravishankerchaturvedi/writing-engine/main/skills/writing-engine/SKILL.md
```

## Procedure

1. Prepare a bounded JSON research brief with public source URLs.
2. Prepare a voice JSON file with style constraints, not a real person's private material.
3. Run `writing-engine brief.json voice.json --json`, or pass one bundled fixture containing `brief` and `voice` objects.
4. Check the returned `sources`, `voice_applied` and `checks` before sharing the draft.

The tool never fetches sources, calls a model, or invents contact values. The
agent is responsible for checking that each cited URL supports the evidence.

## Exit codes

- `0`: a draft was created.
- `64`: input is missing, malformed, or fails validation.
