"""Build a source-aware draft from a research brief and a voice file.

The implementation is deliberately deterministic: an agent can inspect the
brief, the voice constraints, and the cited evidence before sharing a draft.
It does not call a model or fetch a URL.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


REQUIRED_BRIEF = ("topic", "audience", "claim", "evidence")
REQUIRED_VOICE = ("name", "tone", "rhythm")


def load_json_file(path: str | Path) -> dict[str, Any]:
    """Load one JSON object and give a useful error for malformed input."""

    source = Path(path)
    try:
        value = json.loads(source.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"file not found: {source}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in {source}: {exc.msg}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{source} must contain a JSON object")
    return value


def _require_fields(value: dict[str, Any], required: tuple[str, ...], label: str) -> None:
    missing = [
        field
        for field in required
        if field not in value
        or value[field] is None
        or (isinstance(value[field], str) and not value[field].strip())
    ]
    if missing:
        raise ValueError(f"{label} is missing: {', '.join(missing)}")


def _evidence_lines(evidence: list[dict[str, Any]]) -> tuple[list[str], list[str]]:
    points: list[str] = []
    sources: list[str] = []
    for index, item in enumerate(evidence, start=1):
        if not isinstance(item, dict) or not item.get("point") or not item.get("source"):
            raise ValueError(f"evidence item {index} needs point and source")
        points.append(str(item["point"]).strip().rstrip("."))
        sources.append(str(item["source"]).strip())
    if not points:
        raise ValueError("evidence must contain at least one item")
    return points, sources


def draft_text(brief: dict[str, Any], voice: dict[str, Any]) -> dict[str, Any]:
    """Return a draft and its provenance from two validated JSON objects."""

    _require_fields(brief, REQUIRED_BRIEF, "brief")
    _require_fields(voice, REQUIRED_VOICE, "voice")
    if not isinstance(brief["evidence"], list):
        raise ValueError("brief evidence must be a list")
    points, sources = _evidence_lines(brief["evidence"])
    avoid = [str(item) for item in voice.get("avoid", [])]
    preferred = [str(item) for item in voice.get("preferred_words", [])]
    rhythm = str(voice["rhythm"]).strip().lower()

    opening = f"{brief['audience']} do not need more noise about {brief['topic']}."
    claim = str(brief["claim"]).strip().rstrip(".")
    if rhythm in {"short", "crisp"}:
        body = f"{opening} {claim}."
        body += " " + " ".join(f"{point}." for point in points)
    else:
        body = f"{opening} {claim}. " + " ".join(f"{point}." for point in points)
    action = str(brief.get("action", "Save this brief and test the next small step.")).strip()
    draft = f"{body} {action.rstrip('.')}."
    return {
        "status": "ok",
        "voice": voice["name"],
        "topic": brief["topic"],
        "draft": draft,
        "voice_applied": {
            "tone": voice["tone"],
            "rhythm": voice["rhythm"],
            "preferred_words": preferred,
            "avoid": avoid,
        },
        "sources": sources,
        "checks": {
            "evidence_count": len(points),
            "contact_values_included": False,
            "model_called": False,
        },
    }


def draft_from_files(brief_path: str | Path, voice_path: str | Path) -> dict[str, Any]:
    """Load a research brief and voice file, then create a draft."""

    return draft_text(load_json_file(brief_path), load_json_file(voice_path))


def draft_from_example(path: str | Path) -> dict[str, Any]:
    """Run a bundled fixture containing ``brief`` and ``voice`` objects."""

    fixture = load_json_file(path)
    if not isinstance(fixture.get("brief"), dict) or not isinstance(fixture.get("voice"), dict):
        raise ValueError("single-file input must contain brief and voice objects")
    return draft_text(fixture["brief"], fixture["voice"])
