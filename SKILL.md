---
name: writing-engine
description: Draft source-aware copy from a bounded research brief and a voice JSON file. Use it when an agent needs a reviewable draft that preserves evidence provenance and explicit style constraints.
version: 0.1.0
author: Ravi Shanker Chaturvedi
license: MIT
---

# writing-engine

Use `writing-engine <brief.json> <voice.json> --json` (or one bundled fixture)
to create a deterministic draft. The brief must contain `topic`, `audience`, `claim` and evidence items
with `point` and `source`; the voice must contain `name`, `tone` and `rhythm`.

Check the returned `sources`, `voice_applied` and `checks` before publication.
The tool does not fetch URLs, call a model or accept private contact data.
