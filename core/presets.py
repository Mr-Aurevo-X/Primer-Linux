# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from copy import deepcopy
from pathlib import Path

from core import settings as app_settings


def list_presets() -> dict[str, str]:
    cfg = app_settings.load_settings()
    raw = cfg.get("presets")
    return dict(raw) if isinstance(raw, dict) else {}


def save_preset(app_id: str, options: str) -> None:
    cfg = app_settings.load_settings()
    presets = deepcopy(list_presets())
    presets[app_id] = options
    cfg["presets"] = presets
    app_settings.save_settings(cfg)


def preset_for(app_id: str) -> str:
    saved = list_presets().get(app_id, "")
    if saved:
        return saved
    try:
        from suite_common.steam_library import get_steam_launch_options

        return get_steam_launch_options(app_id)
    except OSError:
        return ""


def apply_preset_to_steam(app_id: str) -> Path:
    from suite_common.steam_library import set_steam_launch_options

    options = list_presets().get(app_id, "")
    return set_steam_launch_options(app_id, options)


BUILTIN: tuple[tuple[str, str], ...] = (
    ("PROTON_USE_WINED3D=1 %command%", "WineD3D fallback"),
    ("PROTON_NO_ESYNC=1 %command%", "Disable esync"),
    ("PROTON_NO_FSYNC=1 %command%", "Disable fsync"),
    ("gamemoderun %command%", "GameMode"),
    ("DXVK_HUD=fps %command%", "DXVK FPS HUD"),
)
