"""Compatibility shim for running from a workspace that contains ./franky.

The installable Python package lives in ./franky/.  When the current working
 directory is the workspace root, Python sees this outer directory first as the
 top-level ``franky`` package. Re-export the actual package implementation so
 ``import franky`` behaves the same as the editable installation.
"""

from importlib import import_module
from pathlib import Path

# Let imports such as ``import franky.robot`` resolve to the actual package
# sources in ./franky/robot.py.
_inner_pkg_dir = Path(__file__).resolve().parent / "franky"
if str(_inner_pkg_dir) not in __path__:
    __path__.append(str(_inner_pkg_dir))

_impl = import_module("franky.franky")

for _name, _value in _impl.__dict__.items():
    if _name in {"__builtins__", "__cached__", "__loader__", "__name__", "__package__", "__path__", "__spec__"}:
        continue
    globals()[_name] = _value

__all__ = getattr(
    _impl,
    "__all__",
    [name for name in globals() if not name.startswith("_")],
)
