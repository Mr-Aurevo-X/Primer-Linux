# Privacy — Primer

This page describes exactly what Primer sends over the network, what it stores on your computer,
and how to remove it.

## Summary

- The publisher (Mr-Aurevo-X) runs **no server** for this app and receives **no data** from it.
- There is **no telemetry**, no analytics, no crash reporting and no account.
- Everything runs on your computer. **The app does not contact the network when it starts**,
  unless you turn on the update check at startup (off by default).
- Any connection to the internet reveals at least your **public IP address** to the server that is
  contacted, plus normal HTTP data (time of the request, User-Agent).

## Network connections

### Update check — only when you ask, or at startup if you turn it on (off by default)

| When | Host | What is sent | How to turn it off |
|------|------|--------------|--------------------|
| You click **Check for updates** in the title bar, or the app starts while **Settings → Check for updates on startup** is on | `api.github.com` | One anonymous `GET /repos/Mr-Aurevo-X/Primer-Linux/releases`, with the User-Agent `Primer`. Nothing is downloaded or installed: if a newer Flatpak exists, the app shows the `curl` and `flatpak install` commands for you to copy. While the repository has no public release, the check reports that no release is published yet. | Leave the startup option off (the default) and do not click the button. |

### Opened in your browser (the app sends nothing itself)

`github.com` (releases), `discord.com` (contact, donation page). These sites
apply their own privacy policies.

## What is stored on your computer

Inside the Flatpak sandbox, the app's `~/.config` and `~/.local/share` are redirected to
`~/.var/app/io.github.mraurevox.primer/`.

| Location | Content |
|----------|---------|
| `~/.var/app/io.github.mraurevox.primer/config/Mr-Aurevo-X/linux-flatpak-suite/primer/settings.json` | Language, last page, update check at startup on/off; your launch option presets. |
| `~/.config/linux-flatpak-primer/theme.json` | Theme preset and colours you save in Settings. |

Changes made **outside** these folders, only when you start them: Primer writes launch options into Steam's `userdata/<id>/config/localconfig.vdf` (a `localconfig.vdf.bak-<date>` copy is kept; Steam must be closed) and can change the default audio output.

## How to remove everything

1. Uninstall the app: `flatpak uninstall --user --delete-data io.github.mraurevox.primer`
   (`--delete-data` removes `~/.var/app/io.github.mraurevox.primer/`).
2. Delete `~/.config/linux-flatpak-primer/` (theme).
3. Delete the `localconfig.vdf.bak-*` copies left in `~/.local/share/Steam/userdata/<id>/config/` if you no longer need them.

## Contact

Questions: open an issue on <https://github.com/Mr-Aurevo-X/Primer-Linux/issues>.
Security problems: see [SECURITY.md](SECURITY.md).
