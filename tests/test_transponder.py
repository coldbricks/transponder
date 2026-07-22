"""Tests for transponder."""

from __future__ import annotations

import pytest

from transponder import Transponder, __version__


def test_version() -> None:
    assert __version__ == "0.1.0"


def test_update_notifies() -> None:
    seen: list[dict] = []
    t = Transponder({"alt": 0})
    t.subscribe(lambda s: seen.append(dict(s)))
    t.update(alt=1000, squawk="1200")
    assert seen[-1]["alt"] == 1000
    assert t.state["squawk"] == "1200"


def test_no_notify_when_unchanged() -> None:
    seen: list[dict] = []
    t = Transponder({"alt": 0})
    t.subscribe(lambda s: seen.append(dict(s)))
    t.update(alt=0)
    assert seen == []


def test_unsubscribe() -> None:
    seen: list[dict] = []
    t = Transponder({"x": 1})
    unsub = t.subscribe(lambda s: seen.append(dict(s)))
    t.update(x=2)
    assert len(seen) == 1
    unsub()
    t.update(x=3)
    assert len(seen) == 1


def test_replace() -> None:
    seen: list[dict] = []
    t = Transponder({"a": 1})
    t.subscribe(lambda s: seen.append(dict(s)))
    snap = t.replace({"b": 2})
    assert snap == {"b": 2}
    assert t.state == {"b": 2}
    assert seen[-1] == {"b": 2}


def test_listener_must_be_callable() -> None:
    t = Transponder()
    with pytest.raises(TypeError):
        t.subscribe(None)  # type: ignore[arg-type]
