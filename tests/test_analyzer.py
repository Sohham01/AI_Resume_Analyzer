"""Offline unit tests for AI Resume Analyzer utilities."""

import json
from io import BytesIO
from unittest.mock import MagicMock, patch

import pytest

from utils import gemini_analyzer, pdf_reader


def test_clean_and_parse_json_strips_markdown_fences():
    raw = '```json\n{"ats_score": 84, "strengths": ["Clear impact"]}\n```'
    parsed = gemini_analyzer.clean_and_parse_json(raw)
    assert parsed["ats_score"] == 84
    assert parsed["strengths"] == ["Clear impact"]


def test_clean_and_parse_json_handles_plain_json():
    parsed = gemini_analyzer.clean_and_parse_json('{"match_score": 78}')
    assert parsed == {"match_score": 78}


def test_resolve_api_key_prefers_explicit_then_env(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "env-key")
    assert gemini_analyzer.resolve_api_key("user-key") == "user-key"
    assert gemini_analyzer.resolve_api_key("") == "env-key"
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert gemini_analyzer.resolve_api_key(None) == ""


def test_analyze_resume_returns_error_payload_when_key_missing(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    result = gemini_analyzer.analyze_resume("Sample resume text")
    assert result["error"] is True
    assert "API Key" in result["message"]


def test_analyze_resume_parses_mocked_gemini_response():
    mock_model = MagicMock()
    mock_model.generate_content.return_value = MagicMock(
        text=json.dumps({"ats_score": 91, "summary": "Strong ML background"})
    )
    with patch.object(gemini_analyzer, "get_model", return_value=mock_model):
        report = gemini_analyzer.analyze_resume("Resume text", api_key="fake-key")
        assert report["ats_score"] == 91
        assert report["summary"] == "Strong ML background"


def test_pdf_reader_sanitizes_cid_tokens():
    cleaned = pdf_reader._sanitize("  Python (cid:127) FastAPI  ")
    assert cleaned == "Python  FastAPI"


def test_extract_text_raises_on_empty_pdf():
    with (
        patch.object(pdf_reader, "_try_pymupdf", return_value="   "),
        pytest.raises(ValueError, match="No extractable text"),
    ):
        pdf_reader.extract_text(BytesIO(b"%PDF-1.4"))
