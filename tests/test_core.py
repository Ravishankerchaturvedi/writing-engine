import json

import pytest

from writing_engine.core import draft_from_files, draft_text


def brief():
    return {
        "topic": "public research notes",
        "audience": "small teams",
        "claim": "a bounded brief makes writing easier to review",
        "evidence": [{"point": "each claim has a source", "source": "https://example.org/report"}],
        "action": "Review the evidence before publishing",
    }


def voice():
    return {
        "name": "clear-guide",
        "tone": "calm and practical",
        "rhythm": "short",
        "preferred_words": ["clear"],
        "avoid": ["hype"],
    }


def test_draft_contains_claim_and_provenance():
    result = draft_text(brief(), voice())
    assert result["status"] == "ok"
    assert "bounded brief" in result["draft"]
    assert result["sources"] == ["https://example.org/report"]
    assert result["checks"]["model_called"] is False


def test_files_round_trip(tmp_path):
    brief_path = tmp_path / "brief.json"
    voice_path = tmp_path / "voice.json"
    brief_path.write_text(json.dumps(brief()), encoding="utf-8")
    voice_path.write_text(json.dumps(voice()), encoding="utf-8")
    assert draft_from_files(brief_path, voice_path)["voice"] == "clear-guide"


def test_missing_evidence_is_rejected():
    invalid = brief()
    invalid["evidence"] = []
    with pytest.raises(ValueError, match="at least one"):
        draft_text(invalid, voice())
