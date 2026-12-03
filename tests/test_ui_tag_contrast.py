"""Regression check for the 2026-12-03 tag contrast fix in ui.py.

The step tags (.tag.vio "02", .tag.ok "03") are 9.9px Geist Mono text, so they
need 4.5:1 against every surface they can sit on, in both themes.
"""
import re
from pathlib import Path

import pytest

SRC = (Path(__file__).resolve().parent.parent / "ui.py").read_text(encoding="utf-8")


def _lum(hex_):
    c = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    x, y = sorted((_lum(a), _lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def theme(name):
    block = re.search(r'\[data-theme="%s"\]\s*\{(.*?)\}' % name, SRC, re.S).group(1)
    return dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", block))


def tag_colour_var(cls):
    m = re.search(r"\.tag\.%s\s*\{\s*color:\s*var\(--([\w-]+)\)" % cls, SRC)
    assert m, ".tag.%s must take its colour from a theme token" % cls
    return m.group(1)


@pytest.mark.parametrize("theme_name", ["light", "dark"])
@pytest.mark.parametrize("cls", ["ok", "vio"])
@pytest.mark.parametrize("surface", ["bg", "panel", "card"])
def test_step_tags_meet_aa(theme_name, cls, surface):
    t = theme(theme_name)
    fg = t[tag_colour_var(cls)]
    assert contrast(fg, t[surface]) >= 4.5, (theme_name, cls, surface, fg)
