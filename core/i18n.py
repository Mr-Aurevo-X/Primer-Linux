# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations
from suite_common.i18n_base import set_language as _set, language as _lang, t as _t

_STRINGS: dict[str, dict[str, str]] = {
    "page_presets": {"fr": "Préréglages", "en": "Presets"},
    "page_audio": {"fr": "Audio", "en": "Audio"},
    "presets_intro": {
        "fr": "Options de lancement Proton par jeu — enregistrement local ou écriture dans Steam.",
        "en": "Per-game Proton launch options — save locally or write to Steam.",
    },
    "audio_intro": {
        "fr": "Liste et active les sorties audio PipeWire/PulseAudio sur l'hôte (via flatpak-spawn).",
        "en": "List and activate PipeWire/PulseAudio sinks on the host (via flatpak-spawn).",
    },
    "presets_hint": {
        "fr": "Enregistrer = profil local. Appliquer à Steam = écrit dans localconfig.vdf (lance le jeu une fois dans Steam si absent).",
        "en": "Save = local profile. Apply to Steam = writes localconfig.vdf (launch the game in Steam once if missing).",
    },
    "saved_profile": {
        "fr": "Profil enregistré : {profile}",
        "en": "Saved profile: {profile}",
    },
    "use": {"fr": "Utiliser", "en": "Use"},
    "game": {"fr": "Jeu", "en": "Game"},
    "no_games": {"fr": "Aucun jeu Steam détecté.", "en": "No Steam games detected."},
    "save": {"fr": "Enregistrer", "en": "Save"},
    "saved": {"fr": "Préréglage enregistré pour {app_id}", "en": "Preset saved for {app_id}"},
    "apply_steam": {"fr": "Appliquer à Steam", "en": "Apply to Steam"},
    "applied_steam": {
        "fr": "Options écrites dans {path} (copie .bak conservée). Steam doit être fermé pendant l'écriture, sinon il l'écrase en quittant.",
        "en": "Options written to {path} (.bak copy kept). Steam must be closed while writing, or it overwrites the file on exit.",
    },
    "refresh": {"fr": "Actualiser", "en": "Refresh"},
    "sink_active": {"fr": "Sortie audio active : {profile}", "en": "Active audio output: {profile}"},
}


def set_language(lang: str) -> None:
    _set(lang)


def language() -> str:
    return _lang()


def t(key: str, **kwargs: object) -> str:
    code = _lang()
    entry = _STRINGS.get(key, {})
    if entry:
        text = entry.get(code) or entry.get("fr") or key
        return text.format(**kwargs) if kwargs else text
    return _t(key, **kwargs)
