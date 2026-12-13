# Third-party notices — Primer

Primer is licensed under GPL-3.0-or-later (see `LICENSE`). It is written in Python and uses only
the Python standard library and PyGObject (GTK 4, libadwaita), all provided by the Flatpak runtime.

## Bundled in the Flatpak

| Component | Version | License | Use |
|---|---|---|---|
| Uni-UI kit (`ui_kit/`) | — | GPL-3.0-or-later (Mr-Aurevo-X) | shared shell, theme, dialogs |
| `suite_common/` | — | GPL-3.0-or-later (Mr-Aurevo-X) | Steam library, updates, shared helpers |

## Provided by the Flatpak runtime (not bundled)

**GNOME Platform 51** (`org.gnome.Platform//51`, from Flathub): Python 3, PyGObject, GTK 4,
libadwaita, GLib and their dependencies, each under its own license (mostly LGPL-2.1-or-later,
GPL-2.0-or-later, MIT, PSF-2.0). The runtime ships its license files under `/usr/share/licenses`
inside the sandbox.

## Used on the host only when you start the feature

These programs are not shipped with the app. They run on your system through
`flatpak-spawn --host` and keep their own licenses:

- `pactl` (PulseAudio / PipeWire) — Audio tab: list outputs and set the default one;
