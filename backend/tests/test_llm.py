"""llm.generate against a fake Gemini client: empty replies, busy errors, deadlines."""
import logging
from types import SimpleNamespace as NS

from pydantic import BaseModel

from app import llm


class Out(BaseModel):
    sentences: list[str]


def empty_reply(finish="RECITATION"):
    return NS(text="", candidates=[NS(finish_reason=NS(name=finish), finish_message=None)],
              prompt_feedback=None,
              usage_metadata=NS(prompt_token_count=900, candidates_token_count=0, thoughts_token_count=0))


def ok_reply():
    return NS(text='{"sentences": ["A river flows."]}')


class FakeModels:
    def __init__(self, script):
        self.script, self.calls = script, []

    def generate_content(self, model, contents, config):
        self.calls.append(model)
        step = self.script[model].pop(0)
        if isinstance(step, Exception):
            raise step
        return step


def use(monkeypatch, script, models=("lite", "flash")):
    fm = FakeModels(script)
    monkeypatch.setenv("GEMINI_API_KEY", "test")
    monkeypatch.setattr(llm, "_get_client", lambda: NS(models=fm))
    monkeypatch.setattr(llm, "GEMINI_MODELS", list(models))
    monkeypatch.setattr(llm, "GEMINI_FALLBACK_MODELS", [])
    monkeypatch.setattr(llm.time, "sleep", lambda s: None)
    llm._dead_models.clear()
    return fm


def test_blocked_empty_reply_is_logged_and_not_retried_on_that_model(monkeypatch, caplog):
    fm = use(monkeypatch, {"lite": [empty_reply()], "flash": [Exception("503 UNAVAILABLE high demand"), ok_reply()]})
    with caplog.at_level(logging.WARNING, logger="setu.llm"):
        out = llm.generate("p", Out, system="s", timeout_s=20)
    assert out.sentences == ["A river flows."] and llm.last_failure == ""
    assert fm.calls == ["lite", "flash", "flash"]  # lite blocked this prompt: skipped in round 2
    assert "finish=RECITATION" in caplog.text and "tokens in=900" in caplog.text


def test_busy_everywhere_reports_busy(monkeypatch):
    busy = Exception("503 UNAVAILABLE. This model is currently experiencing high demand.")
    use(monkeypatch, {"lite": [busy, busy], "flash": [busy, busy]})
    assert llm.generate("p", Out, system="s", timeout_s=20) is None
    assert llm.last_failure == "busy"


def test_fallback_models_are_tried_last(monkeypatch):
    fm = use(monkeypatch, {"lite": [empty_reply("SAFETY")], "flash": [Exception("504 DEADLINE_EXCEEDED")],
                           "spare": [ok_reply()]})
    monkeypatch.setattr(llm, "GEMINI_FALLBACK_MODELS", ["spare"])
    assert llm.generate("p", Out, system="s", timeout_s=20, attempts=1) is not None
    assert fm.calls == ["lite", "flash", "spare"]


def test_deadline_stops_new_calls(monkeypatch):
    fm = use(monkeypatch, {"lite": [ok_reply()], "flash": [ok_reply()]})
    assert llm.generate("p", Out, system="s", timeout_s=20, deadline=llm.time.monotonic() + 1) is None
    assert fm.calls == [] and llm.last_failure == "timeout"
