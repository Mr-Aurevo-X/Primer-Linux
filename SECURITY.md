# Security policy — Primer

## Supported versions

Only the latest Flatpak release, published on <https://github.com/Mr-Aurevo-X/Primer-Linux/releases>, receives security fixes. Please check
that a problem still exists there before reporting it.

## Reporting a vulnerability

Please report security problems **privately**, never in a public issue, pull request or Discord
message:

1. Open <https://github.com/Mr-Aurevo-X/Primer-Linux/security/advisories/new>
   (repository → **Security** tab → **Report a vulnerability**).
2. Describe the problem, the app version (Settings), your distribution and the steps to
   reproduce. A proof of concept helps, but please do not include other people's data.

What to expect: this is a free project maintained by one person in their spare time. You will
get an answer as soon as possible, usually within a few days. Fixes ship as a new release,
credited to you in the release notes if you wish. There is no bug bounty.

## Scope

- a change to `localconfig.vdf` other than `Software/Valve/Steam/apps/<appid>/LaunchOptions`, or a value reaching `pactl` as an option;
- network traffic other than what [`PRIVACY.md`](PRIVACY.md) describes;
- a Flatpak permission broader than the app needs.

Out of scope: problems that need an attacker who already runs code as your user outside the
sandbox, the intended features themselves (they change what you confirm), and modified builds
from other sources.

## Design notes

- Only `Software/Valve/Steam/apps/<appid>/LaunchOptions` is edited in `localconfig.vdf`, a `.bak` copy is kept and the file is replaced atomically; nothing is written while Steam runs.
- Primer gets `--talk-name=org.freedesktop.Flatpak` to run the host commands listed in
  `THIRD_PARTY_NOTICES.md`, with argument lists, never a shell built from your input.
- The update check only reads the public releases list and never downloads or installs anything.
- Tests for these rules: `tests/` (`./scripts/run-tests.sh`), run on fixtures only.
