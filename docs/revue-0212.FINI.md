# Revue du 02/12/2026 — questfleet-showcase — FINI

- Branche : https://github.com/anthohunt/questfleet-showcase/tree/revue-0212 (rien n'est fusionné dans `main`)
- Comparaison avec main : https://github.com/anthohunt/questfleet-showcase/compare/main...revue-0212
- Run CI vert : https://github.com/anthohunt/questfleet-showcase/actions/runs/46907826587 (12 tests, workflow `.github/workflows/checks.yml`)
- Audit complet (31 critiques) : `docs/audit-0212.md`

## Ce qui a été fait sur `revue-0212`

1. `.claude/settings.json` retiré, `.claude/` ignoré.
2. Ajout de l'animation de démo (vrai tableau de bord, casques de démo, EN et FR) et du schéma d'architecture. Ils viennent de la branche `refonte`, mais j'ai repris les fichiers sans son historique. Le nom de l'organisation est masqué dans l'en-tête de l'animation, qui passe de 2,9 à 2,6 Mo.
3. README anglais et français réécrits : titre et accroche d'abord, puis la démo, un encadré « dépôt vitrine, rien à installer », le problème, les fonctions, l'architecture expliquée, un état daté, l'auteur et les droits.
4. Tests (`tests/test_showcase.py`) et CI. Ils vérifient la même structure EN/FR, les images présentes et décrites, les SVG et GIF valides et légers, l'absence d'e-mail, d'IP, de chemin local, de secret, de lien de fichier Drive et de nom d'organisation interdit (stocké haché).

## Statut de chaque critique de l'audit

| # | Critique (résumé) | Statut |
|---|---|---|
| C1 | `.claude/settings.json` publié (bypassPermissions, e-mail) | **fait** sur la pointe de la branche. Le fichier reste dans le commit 952bce8 de `revue-0212` : **à valider par Anthony**, fusionner en *squash* puis supprimer la branche. |
| C2 | Liens Google Drive dans l'historique de `refonte` | **à valider par Anthony** : retirer le partage public des vidéos dans Drive, puis supprimer la branche `refonte`. Son contenu utile est déjà repris ici, sans son historique. |
| C3 | Adresse e-mail institutionnelle dans les commits de `refonte` | **à valider par Anthony** : même geste, supprimer `refonte`. `revue-0212` ne contient aucun de ces commits. |
| C4 | Meilleur README resté sur `refonte` | **fait** (contenu repris et retravaillé). Suppression de `refonte` à valider. |
| C5 | Aucun visuel | **fait** : vraie capture animée du tableau de bord, schéma d'architecture. |
| C6 | « In service, agent 1.0.44 » faux | **fait** : état daté, numéro de version retiré. |
| C7 | « Voice message » et « 38 headsets » ambigus | **fait** : parole en direct au micro, « 17 casques avec l'agent sur 38 gérés dans HMS ». Ces chiffres sont repris de la branche `refonte` d'Anthony et ne sont prouvés par aucun fichier : **à valider par Anthony**. |
| C8 | La fiche du site reprend le README faux | **à valider par Anthony** : régénérer la fiche après fusion dans `main`. |
| C9 | Aucun résultat chiffré mesuré | **non fait** : aucune mesure (latence, taux d'acquittement) dans le dépôt. Anthony doit les fournir depuis l'historique des commandes du serveur. |
| C10 | Rôle, contexte, dates absents | **fait** pour les dates et le contexte. « Conçu et développé par Anthony Hunt » est **à valider** : seul ou en équipe ? |
| C11 | Pas dit que rien n'est exécutable | **fait** (encadré « Showcase repository »). |
| C12 | Versions EN/FR différentes | **fait** (même structure, vérifiée par test). |
| C13 | Description GitHub ≠ accroche | **fait** côté README (accroche = description actuelle). Réglage GitHub proposé plus bas. |
| C14 | Navigation avant le titre | **fait** : titre et accroche en tête, auteur en pied de page. |
| C15 | Jargon non expliqué | **fait** : HMS, MQTT, TURN, GridStack, Traefik expliqués ou situés. |
| C16 | « No fleet management console can do it » | **fait** : « HMS cannot do it either ». |
| C17 | Pas de licence ni de mention de droits | **fait** : « © 2026 Anthony Hunt. All rights reserved » en pied. |
| C18 | `og:image` de la fiche = affiche d'un autre projet | **à valider par Anthony** (site). |
| C19 | Identité d'auteur incohérente | **non fait** : je ne réécris pas l'historique de `main`. Les commits de cette revue utilisent l'identité fixée par la session (Anthony Hunt, adresse du site). Un `.mailmap` publierait des adresses, donc je l'ai écarté. |
| C20 | Messages de commit avec URL de session, langues mêlées | **partiel** : mes commits sont en anglais, mais portent la ligne `Claude-Session` imposée par l'outil. Une fusion en *squash* avec un message propre la fait disparaître de `main`. |
| C21 | « securite » sans accent (commit de `refonte`) | **à valider par Anthony** : disparaît avec la suppression de `refonte`. |
| C22 | Branches internes publiques | **à valider par Anthony** : supprimer `refonte`, et `revue-0212` après fusion. |
| C23 | Ni CI ni contrôle | **fait** (tests et CI verts). Pas de vérification des liens externes en CI : LinkedIn bloque les robots, le test serait instable. |
| C24 | Version citée sans release | **fait** : le numéro est retiré, donc une release n'est pas nécessaire. |
| C25 | Topics pauvres | **à valider par Anthony** (proposition plus bas). |
| C26 | Lien non canonique | **fait** dans les README (`/en/?p=questfleet`). Homepage GitHub proposée plus bas. |
| C27 | Franglais en français | **fait** : « diffuser (casting) », « serveur de messages MQTT ». |
| C28 | Anglais calqué du français | **fait**. |
| C29 | Aucun moyen de contact | **à valider par Anthony** : le pied de page renvoie à la fiche et à LinkedIn. Ajouter un formulaire ou une adresse de contact si le site en propose un (non vérifié). |
| C30 | Dépôt de 11 Mo | **partiel** : GIF allégés (2,6 Mo chacun). Le poids de `refonte` disparaîtra quand la branche sera supprimée. |
| C31 | Liens LinkedIn et GitHub non testables d'ici | **partiel** : slash final ajouté au lien LinkedIn. **À vérifier à la main** dans un navigateur. |

## Réglages GitHub proposés (non appliqués)

- **Description** : `A web dashboard and an agent on each Meta Quest headset let a teacher see, cast and command a whole room of headsets during a class.`
- **Site (homepage)** : `https://ingevision.cloud/en/?p=questfleet`
- **Topics** : `android`, `meta-quest`, `virtual-reality`, `education`, `device-management`, `mqtt`, `webrtc`, `fastapi`, `openxr`, `showcase`

Commande :

```sh
gh api -X PATCH repos/anthohunt/questfleet-showcase -f description='…' -f homepage='https://ingevision.cloud/en/?p=questfleet'
gh api -X PUT repos/anthohunt/questfleet-showcase/topics -f 'names[]=android' -f 'names[]=meta-quest' …
```

## Gestes de production à valider par Anthony

1. Relire l'animation (`docs/demo.gif`, `docs/demo.fr.gif`) : vérifier que le masque cache bien le nom de l'organisation et qu'aucun autre nom n'apparaît.
2. Confirmer « 17 casques sur 38 », « septembre à octobre 2026 », « depuis le 6 novembre 2026 » et « conçu et développé par ».
3. Fusionner `revue-0212` dans `main` en **squash**, avec un message propre. Avant, retirer si besoin `docs/audit-0212.md` et ce fichier.
4. Retirer le partage public des vidéos Google Drive, puis supprimer les branches `refonte` et `revue-0212`.
5. Appliquer les réglages GitHub ci-dessus.
6. Site ingevision.cloud : régénérer la fiche QuestFleet depuis le nouveau `main`, mettre `og:image` sur une vraie capture de QuestFleet (pas l'affiche d'un autre projet), aligner l'encadré « At a glance ». L'image `img/questfleet.webp` de la page d'accueil montre des casques et un ordinateur dessinés autour de la capture : envisager de la remplacer par une image tirée de l'animation.
7. Vérifier à la main les liens LinkedIn et GitHub.
