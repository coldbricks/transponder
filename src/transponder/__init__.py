"""transponder: state broadcasting to registered listeners."""

from __future__ import annotations

import copy
import threading
from typing import Any, Callable, Dict, List, Mapping, Optional

__all__ = ["Transponder"]
__version__ = "0.1.0"

Listener = Callable[[Mapping[str, Any]], None]


class Transponder:
    """Holds a state dict and emits copies to listeners whenever it changes."""

    def __init__(self, initial: Optional[Mapping[str, Any]] = None) -> None:
        self._state: Dict[str, Any] = dict(initial or {})
        self._listeners: List[Listener] = []
        self._lock = threading.RLock()

    def subscribe(self, listener: Listener) -> Callable[[], None]:
        """Register *listener*; returns an unsubscribe callable."""
        if not callable(listener):
            raise TypeError("listener must be callable")
        with self._lock:
            self._listeners.append(listener)

        def unsubscribe() -> None:
            with self._lock:
                try:
                    self._listeners.remove(listener)
                except ValueError:
                    pass

        return unsubscribe

    @property
    def state(self) -> Dict[str, Any]:
        with self._lock:
            return copy.deepcopy(self._state)

    def update(self, **kwargs: Any) -> Dict[str, Any]:
        """Merge kwargs into state and notify listeners if anything changed."""
        with self._lock:
            changed = False
            for k, v in kwargs.items():
                if k not in self._state or self._state[k] != v:
                    self._state[k] = v
                    changed = True
            snapshot = copy.deepcopy(self._state)
            listeners = list(self._listeners) if changed else []
        for listener in listeners:
            listener(snapshot)
        return snapshot

    def replace(self, new_state: Mapping[str, Any]) -> Dict[str, Any]:
        """Replace entire state; notify if different."""
        with self._lock:
            incoming = dict(new_state)
            changed = incoming != self._state
            self._state = incoming
            snapshot = copy.deepcopy(self._state)
            listeners = list(self._listeners) if changed else []
        for listener in listeners:
            listener(snapshot)
        return snapshot
