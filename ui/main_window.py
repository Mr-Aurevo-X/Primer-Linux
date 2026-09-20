# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from gi.repository import Adw, Gtk

from suite_common.window_base import BaseMainWindow
from ui.pages.audio_page import AudioPage
from ui.pages.presets_page import PresetsPage


class MainWindow(BaseMainWindow):
    def __init__(self, application: Adw.Application) -> None:
        super().__init__(
            application,
            default_page="presets",
            nav_items=[
                ("presets", "page_presets"),
                ("audio", "page_audio"),
            ],
            page_factory=self._factory,
        )

    def _factory(self, key: str) -> Gtk.Widget:
        if key == "presets":
            return PresetsPage(self)
        if key == "audio":
            return AudioPage(self)
        raise KeyError(key)
