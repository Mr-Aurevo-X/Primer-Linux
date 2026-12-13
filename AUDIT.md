# Audit — Primer-Linux

Dépôt autonome tiré de `apps/primer` du monorepo `linux-flatpak-suite` (branche
`verif/linux-audit`, 2026-12-13) avec son historique (`git subtree split`). Le code partagé
(`infra/suite_common`) et le kit Uni-UI (`ui_kit/`) sont copiés dans le dépôt.

## Changements à la séparation

- `suite_common/` copié depuis `infra/suite_common` ; le manifest ne référence plus `../../infra`.
- Vérification des mises à jour (opt-in, désactivée par défaut) : cible `Mr-Aurevo-X/Primer-Linux` (au lieu de
  `linux-flatpak-releases`). Tant que le dépôt est privé ou sans release, le bouton affiche
  « Aucune release publiée pour le moment » ; la vérification au démarrage reste silencieuse.
- Tests de `suite_common` (mises à jour, VDF Steam) copiés dans `tests/`.
- Fichiers légaux GPL-3.0-or-later (LICENSE, LICENSE.fr.md, NOTICE, PRIVACY, SECURITY, TERMS,
  THIRD_PARTY_NOTICES, TRADEMARK) adaptés à l'app ; README en anglais.
- `packaging/build-flatpak.sh` produit `dist/io.github.mraurevox.primer.flatpak` ;
  `packaging/RELEASE_NOTES.md` : notes de la release en anglais.
- App-id inchangé (`io.github.mraurevox.primer`), chemins de configuration inchangés
  (`~/.var/app/…/config/Mr-Aurevo-X/linux-flatpak-suite/primer/`) : les données existantes restent.
- Publié le 2026-12-13 avec l'accord de l'utilisateur : dépôt public `Mr-Aurevo-X/Primer-Linux`, release `v1.2.0` (bundle Flatpak GNOME 51 uniquement). Aucun autre réglage GitHub modifié.

## Audit de la suite — Primer — options de lancement Proton, audio

**Vérifié** : pages Préréglages et Audio s'ouvrent (sinks réels de l'hôte listés en lecture) ; écriture `localconfig.vdf` testée sur fixture.

**Corrigé**
- **Build Flatpak cassé** : `install ../../infra/...` (le chemin n'existe pas dans le dossier de build).
- **Écriture `localconfig.vdf` dangereuse** : premier `"<appid>"` trouvé n'importe où (ex. `apptickets`), `re.sub` cassait les `\` et plantait sur `\g<0>`, une option contenant `\"` corrompait le fichier à la 2ᵉ écriture. Analyseur VDF ciblé sur `Software/Valve/Steam/apps/<appid>`, copie `.bak-<date>`, remplacement atomique, refus si Steam tourne (contrôle hôte).
- Message « redémarre Steam si besoin » faux (Steam écrase le fichier en quittant) → « Steam doit être fermé ».
- Liste des sorties audio (`pactl` sur l'hôte, 8 s) dans le fil GTK → thread ; « Utiliser » affichait « profil enregistré ».

**Reste** : dans le Flatpak, le contrôle « Steam tourne » est impossible (PID de l'hôte invisibles) → seul l'avertissement protège ; le profil audio enregistré n'est jamais réappliqué automatiquement (bouton « Enregistrer » sans effet visible) ; compte Steam choisi = `localconfig.vdf` le plus récent.
