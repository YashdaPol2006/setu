"""Thin, defensive wrapper around Gemini (google-genai SDK).

Every call: structured JSON output validated by pydantic, a timeout, one retry,
and a model fallback list. It never raises: on any failure it returns None and
the caller uses its safe fallback, so the demo never shows an error.
"""

from __future__ import annotations

import logging
import os
import time
from typing import TypeVar

from pydantic import BaseModel, ValidationError

from .config import AI_TEMPERATURE, GEMINI_FALLBACK_MODELS, GEMINI_MODELS

log = logging.getLogger("setu.llm")
T = TypeVar("T", bound=BaseModel)

_client = None
_dead_models: set[str] = set()  # models that returned 404 / not found this process

# Why the last generate() call returned None, so callers can tell the student something true:
# "busy" (Google overloaded / quota), "timeout", "blocked" (empty reply, e.g. RECITATION or SAFETY),
# "bad_json", "error", "off", or "" after a success.
last_failure = ""

_BLOCKING_FINISH = {"RECITATION", "SAFETY", "PROHIBITED_CONTENT", "BLOCKLIST", "SPII", "IMAGE_RECITATION",
                    "IMAGE_SAFETY", "OTHER", "LANGUAGE"}


def _all_models() -> list[str]:
    models = list(dict.fromkeys(GEMINI_MODELS + GEMINI_FALLBACK_MODELS))
    return [m for m in models if m not in _dead_models] or models


def _why_empty(resp) -> tuple[str, str]:
    """(finish_reason, details) for a reply with no text. Logged so the cause is visible on Render."""
    finish, parts = "", []
    try:
        cand = (resp.candidates or [None])[0]
        if cand is not None and cand.finish_reason is not None:
            finish = getattr(cand.finish_reason, "name", str(cand.finish_reason))
            parts.append(f"finish={finish}")
            if getattr(cand, "finish_message", None):
                parts.append(f"message={cand.finish_message[:120]}")
        elif cand is None:
            parts.append("no candidates")
        fb = getattr(resp, "prompt_feedback", None)
        if fb is not None and fb.block_reason is not None:
            finish = finish or "PROMPT_BLOCKED"
            parts.append(f"prompt_block={getattr(fb.block_reason, 'name', fb.block_reason)}")
        um = getattr(resp, "usage_metadata", None)
        if um is not None:
            parts.append(f"tokens in={um.prompt_token_count} out={um.candidates_token_count} thoughts={um.thoughts_token_count}")
    except Exception as e:  # never let logging break a request
        parts.append(f"(could not inspect reply: {e})")
    return finish, " ".join(parts)


def enabled() -> bool:
    return bool(os.environ.get("GEMINI_API_KEY"))


def _get_client():
    global _client
    if _client is None:
        from google import genai

        _client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    return _client


def generate(
    prompt: str,
    schema: type[T],
    *,
    system: str,
    timeout_s: float,
    image: tuple[bytes, str] | None = None,
    attempts: int = 2,
    deadline: float | None = None,
) -> T | None:
    """Ask Gemini for JSON matching `schema`. Returns None on any failure (reason in last_failure).
    attempts: rounds over the model list. deadline: time.monotonic() after which no new call starts."""
    global last_failure
    if not enabled():
        last_failure = "off"
        return None
    from google.genai import types

    contents: list = [prompt]
    if image is not None:
        data, mime = image
        contents = [types.Part.from_bytes(data=data, mime_type=mime), prompt]

    config = types.GenerateContentConfig(
        system_instruction=system,
        temperature=AI_TEMPERATURE,
        response_mime_type="application/json",
        response_json_schema=schema.model_json_schema(),
        http_options=types.HttpOptions(timeout=int(timeout_s * 1000)),
    )
    models = _all_models()
    skip: set[str] = set()  # models that blocked this prompt: asking again gives the same empty reply
    for attempt in range(attempts):
        for model in models:
            if model in skip:
                continue
            left = timeout_s if deadline is None else min(timeout_s, deadline - time.monotonic())
            if left < 3:
                log.warning("gemini skipped model=%s schema=%s: out of time", model, schema.__name__)
                last_failure = last_failure or "timeout"
                return None
            config.http_options = types.HttpOptions(timeout=int(left * 1000))
            t0 = time.monotonic()
            try:
                resp = _get_client().models.generate_content(model=model, contents=contents, config=config)
                text = resp.text or ""
                if not text.strip():
                    finish, details = _why_empty(resp)
                    log.warning("gemini empty reply model=%s schema=%s %.1fs %s",
                                model, schema.__name__, time.monotonic() - t0, details)
                    if finish in _BLOCKING_FINISH or finish == "PROMPT_BLOCKED":
                        skip.add(model)
                        last_failure = "blocked"
                    else:
                        last_failure = "bad_json"
                    continue
                out = schema.model_validate_json(text)
                log.info("gemini ok model=%s schema=%s %.1fs", model, schema.__name__, time.monotonic() - t0)
                last_failure = ""
                return out
            except ValidationError as e:
                last_failure = "bad_json"
                log.warning("gemini bad json model=%s schema=%s: %s", model, schema.__name__, e.errors()[:2])
            except Exception as e:  # network, timeout, quota, unknown model...
                msg = str(e)
                log.warning("gemini error model=%s attempt=%d: %s", model, attempt, msg[:300])
                if "API_KEY_INVALID" in msg or "PERMISSION_DENIED" in msg:
                    last_failure = "error"
                    return None  # retrying cannot help
                if "503" in msg or "UNAVAILABLE" in msg or "429" in msg or "RESOURCE_EXHAUSTED" in msg:
                    last_failure = "busy"
                elif "504" in msg or "DEADLINE" in msg or "timed out" in msg.lower() or "timeout" in msg.lower():
                    last_failure = "timeout"
                elif "404" in msg or "not found" in msg.lower():
                    _dead_models.add(model)
                    last_failure = "error"
                else:
                    last_failure = "error"
        if attempt + 1 < attempts:
            time.sleep(1.5)  # Google's "high demand" 503s often clear after a moment
    return None


def ping() -> dict:
    """Used by GET /health/ai to check the key and model before a demo."""
    if not enabled():
        return {"ok": False, "reason": "GEMINI_API_KEY is not set"}

    class Pong(BaseModel):
        ok: bool

    t0 = time.monotonic()
    out = generate('Reply with {"ok": true}.', Pong, system="You reply with JSON only.", timeout_s=15)
    return {
        "ok": bool(out and out.ok),
        "seconds": round(time.monotonic() - t0, 2),
        "models": _all_models(),
        "unavailable_models": sorted(_dead_models),
    }
