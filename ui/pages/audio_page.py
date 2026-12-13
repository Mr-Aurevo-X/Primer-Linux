# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import threading

from gi.repository import Adw, GLib, Gtk

from core import i18n
from core import settings as app_settings
from suite_common.host_probe import audio_sinks, set_default_audio_sink


class AudioPage(Gtk.Box):
    def __init__(self, window: Adw.ApplicationWindow) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        self._window = window
        self._sinks: list[str] = []
        self.set_margin_top(16)
        self.set_margin_bottom(16)
        self.set_margin_start(16)
        self.set_margin_end(16)
        self.set_vexpand(True)

        intro = Gtk.Label(label=i18n.t("audio_intro"))
        intro.set_wrap(True)
        intro.set_xalign(0)
        self.append(intro)

        refresh = Gtk.Button(label=i18n.t("refresh"))
        refresh.connect("clicked", self._refresh)
        self.append(refresh)

        self._sink_row = Adw.ComboRow(title="Sink")
        self.append(self._sink_row)

        save_btn = Gtk.Button(label=i18n.t("save"))
        save_btn.connect("clicked", self._save)
        self.append(save_btn)

        use_btn = Gtk.Button(label=i18n.t("use"))
        use_btn.add_css_class("suggested-action")
        use_btn.connect("clicked", self._use)
        self.append(use_btn)

        self._status = Gtk.Label(label="")
        self._status.set_wrap(True)
        self._status.set_xalign(0)
        self._status.add_css_class("dim-label")
        self.append(self._status)

        self._refresh(None)

    def _refresh(self, _btn: Gtk.Button | None) -> None:
        # pactl runs on the host (flatpak-spawn, up to 8 s): never on the GTK main loop.
        def thread_main() -> None:
            try:
                sinks = audio_sinks()
            except Exception:  # noqa: BLE001
                sinks = []
            GLib.idle_add(self._apply_sinks, sinks)

        threading.Thread(target=thread_main, daemon=True).start()

    def _apply_sinks(self, sinks: list[str]) -> bool:
        self._sinks = sinks
        model = Gtk.StringList()
        for sink in self._sinks:
            model.append(sink)
        self._sink_row.set_model(model)
        profile = app_settings.load_settings().get("audio_profile")
        if isinstance(profile, str) and profile in self._sinks:
            idx = self._sinks.index(profile)
            self._sink_row.set_selected(idx)
            self._status.set_text(i18n.t("saved_profile", profile=profile))
        return False

    def _current_sink(self) -> str | None:
        idx = self._sink_row.get_selected()
        if idx < 0 or idx >= len(self._sinks):
            return None
        return self._sinks[idx]

    def _save(self, _btn: Gtk.Button) -> None:
        sink = self._current_sink()
        if sink is None:
            return
        cfg = app_settings.load_settings()
        cfg["audio_profile"] = sink
        app_settings.save_settings(cfg)
        self._status.set_text(i18n.t("saved_profile", profile=sink))

    def _use(self, _btn: Gtk.Button) -> None:
        sink = self._current_sink()
        if sink is None:
            return

        def work() -> str | None:
            ok, detail = set_default_audio_sink(sink)
            if not ok:
                return detail
            return None

        def done(error: str | None) -> None:
            if error:
                self._status.set_text(error)
            else:
                self._status.set_text(i18n.t("sink_active", profile=sink))

        def thread_main() -> None:
            result = work()
            GLib.idle_add(done, result)

        threading.Thread(target=thread_main, daemon=True).start()
