# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from gi.repository import Adw, Gtk

from core import i18n
from core.presets import BUILTIN, apply_preset_to_steam, preset_for, save_preset
from suite_common.steam_library import list_steam_games


class PresetsPage(Gtk.Box):
    def __init__(self, window: Adw.ApplicationWindow) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        self._window = window
        self.set_margin_top(16)
        self.set_margin_bottom(16)
        self.set_margin_start(16)
        self.set_margin_end(16)
        self.set_vexpand(True)

        intro = Gtk.Label(label=i18n.t("presets_intro"))
        intro.set_wrap(True)
        intro.set_xalign(0)
        self.append(intro)

        self._game_row = Adw.ComboRow(title=i18n.t("game"))
        self._games: list[tuple[str, str]] = []
        for game in list_steam_games():
            self._games.append((game.app_id, game.name))
        if self._games:
            model = Gtk.StringList()
            for _, name in self._games:
                model.append(name)
            self._game_row.set_model(model)
            self._game_row.connect("notify::selected", self._on_game_changed)
        else:
            self._game_row.set_subtitle(i18n.t("no_games"))
        self.append(self._game_row)

        self._entry = Gtk.Entry()
        self._entry.set_placeholder_text("%command%")
        self.append(self._entry)

        builtin_box = Gtk.FlowBox()
        builtin_box.set_selection_mode(Gtk.SelectionMode.NONE)
        builtin_box.set_max_children_per_line(2)
        for value, label in BUILTIN:
            btn = Gtk.Button(label=label)
            btn.connect("clicked", self._apply_builtin, value)
            builtin_box.append(btn)
        self.append(builtin_box)

        save_btn = Gtk.Button(label=i18n.t("save"))
        save_btn.add_css_class("suggested-action")
        save_btn.connect("clicked", self._save)
        apply_btn = Gtk.Button(label=i18n.t("apply_steam"))
        apply_btn.connect("clicked", self._apply_steam)
        actions = Gtk.Box(spacing=8)
        actions.append(save_btn)
        actions.append(apply_btn)
        self.append(actions)

        self._status = Gtk.Label(label=i18n.t("presets_hint"))
        self._status.set_wrap(True)
        self._status.set_xalign(0)
        self._status.add_css_class("dim-label")
        self.append(self._status)

        if self._games:
            self._load_current()

    def _current_app_id(self) -> str | None:
        idx = self._game_row.get_selected()
        if idx < 0 or idx >= len(self._games):
            return None
        return self._games[idx][0]

    def _on_game_changed(self, *_args: object) -> None:
        self._load_current()

    def _load_current(self) -> None:
        app_id = self._current_app_id()
        if app_id is None:
            return
        self._entry.set_text(preset_for(app_id))

    def _apply_builtin(self, _btn: Gtk.Button, value: str) -> None:
        self._entry.set_text(value)

    def _save(self, _btn: Gtk.Button) -> None:
        app_id = self._current_app_id()
        if app_id is None:
            self._status.set_text(i18n.t("no_games"))
            return
        save_preset(app_id, self._entry.get_text().strip())
        self._status.set_text(i18n.t("saved", app_id=app_id))

    def _apply_steam(self, _btn: Gtk.Button) -> None:
        app_id = self._current_app_id()
        if app_id is None:
            self._status.set_text(i18n.t("no_games"))
            return
        save_preset(app_id, self._entry.get_text().strip())
        try:
            config_path = apply_preset_to_steam(app_id)
            self._status.set_text(i18n.t("applied_steam", path=str(config_path)))
        except (OSError, ValueError, RuntimeError) as exc:
            self._status.set_text(str(exc))
