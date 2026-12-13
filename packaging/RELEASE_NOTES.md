# Primer 1.2.0

First release from the standalone `Primer-Linux` repository. Flatpak only: download
`io.github.mraurevox.primer.flatpak`, check its SHA-256, then
`flatpak install --user -y ./io.github.mraurevox.primer.flatpak` (needs `org.gnome.Platform//51` from Flathub).

Same application ID as before (`io.github.mraurevox.primer`): your settings and data are kept.

## Changes

- New app icon (SVG, with 128/256/512 px PNG).
- Sidebar: rows are always repainted (avoids drawing trails with GTK 4.24 GPU renderers).
- README: the app is marked as beta.
- Launch options are written to the right game block of `localconfig.vdf`, with a timestamped `.bak` copy, and only while Steam is closed.
- Audio outputs are listed without freezing the window.
- The update check (manual, or at startup if you turn it on; off by default) now looks at the
  releases of `Mr-Aurevo-X/Primer-Linux`.
- GNOME 51 runtime. Licensed GPL-3.0-or-later; privacy, security and terms documents added.
