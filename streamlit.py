"""Compatibility layer for the Streamlit API used by this project.

If the real Streamlit package is installed, this module proxies to it.
Otherwise it provides a tiny fallback so the app still imports cleanly in
environments where Streamlit is unavailable.
"""

from __future__ import annotations

import importlib.machinery
import importlib.util
import pathlib
import sys
from types import ModuleType


def _load_real_streamlit() -> ModuleType | None:
    current_dir = pathlib.Path(__file__).resolve().parent
    search_paths: list[str] = []

    for entry in sys.path:
        try:
            resolved = pathlib.Path(entry or ".").resolve()
        except OSError:
            search_paths.append(entry)
            continue

        if resolved != current_dir:
            search_paths.append(entry)

    spec = importlib.machinery.PathFinder.find_spec("streamlit", search_paths)
    if spec is None or spec.loader is None or spec.origin == __file__:
        return None

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_REAL_STREAMLIT = _load_real_streamlit()


class _SessionState(dict):
    def __getattr__(self, name: str):
        try:
            return self[name]
        except KeyError as error:
            raise AttributeError(name) from error

    def __setattr__(self, name: str, value):
        self[name] = value


if _REAL_STREAMLIT is not None:
    session_state = _REAL_STREAMLIT.session_state

    def title(text):
        return _REAL_STREAMLIT.title(text)

    def number_input(label, min_value=None, max_value=None):
        return _REAL_STREAMLIT.number_input(label, min_value=min_value, max_value=max_value)

    def button(label):
        return _REAL_STREAMLIT.button(label)

    def write(*args, **kwargs):
        return _REAL_STREAMLIT.write(*args, **kwargs)

    def success(*args, **kwargs):
        return _REAL_STREAMLIT.success(*args, **kwargs)
else:
    session_state = _SessionState()

    def title(text):
        print(text)

    def number_input(label, min_value=None, max_value=None):
        return min_value if min_value is not None else 0

    def button(label):
        return False

    def write(*args, **kwargs):
        print(*args)

    def success(*args, **kwargs):
        print(*args)