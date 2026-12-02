# QuestFleet

**Un tableau de bord web et un agent sur chaque casque Meta Quest permettent à l'enseignant de voir, diffuser et piloter toute une salle de casques pendant un cours.**

[English](README.md) · **Français**

![Le vrai tableau de bord avec des casques de démo : trois casques en diffusion, l'un en grand, un message acquitté par chaque casque, puis une application lancée sur la sélection](docs/demo.fr.gif)

*Enregistrement d'écran du vrai tableau de bord, piloté avec des casques de démo ; la diffusion rejoue une session enregistrée dans un casque. Le nom de l'organisation est masqué dans l'en-tête.*

> **Dépôt vitrine.** Le code et les données de la flotte sont privés. Ce dépôt contient la description, l'animation de démonstration et le schéma d'architecture ; il n'y a rien à installer ni à lancer.

## Le problème

Dans la salle de réalité virtuelle d'une école d'ingénieurs, un enseignant conduit un cours sur des dizaines de casques Meta Quest. La console de Meta, Horizon Managed Services (HMS), gère les comptes et installe les applications, mais elle ne montre pas ce qu'affiche un casque, ne lui envoie pas de message pendant le cours et ne l'empêche pas de se mettre en veille. QuestFleet ajoute ces commandes à côté de HMS, sans le remplacer.

## Ce que fait l'enseignant

- **Voir la flotte.** Chaque casque avec son nom et son groupe repris de HMS : en ligne ou injoignable, porté ou posé, batterie, version de l'agent, alertes.
- **Diffuser (casting).** Écran et son d'un ou plusieurs casques, micro du joueur, une vue en grand ; un mur de diffusion partagé par un lien révocable.
- **Envoyer des messages.** Texte affiché dans le casque par-dessus l'application VR en cours, messages pré-écrits, parole en direct au micro vers un ou tous les casques. Chaque casque acquitte.
- **Lancer des applications et régler.** Lancer une application sur la sélection, régler le volume, garder les casques éveillés et rallumer leur écran, faire sonner un casque pour le retrouver, faire vibrer ses manettes quand il est porté.
- **Mettre à jour l'agent.** HMS installe l'agent ; un casque en retard sur la version publiée se met à jour dès qu'il se signale.

## Architecture

![Architecture : le navigateur de l'enseignant échange commandes et état avec l'API, qui passe par le serveur de messages MQTT jusqu'à l'agent de chaque casque ; chaque casque renvoie son état et, pour la diffusion, son écran et son son, relayés en direct vers le navigateur ; HMS installe l'agent, et une passerelle navigateur en lit noms et groupes](docs/architecture.fr.svg)

- **Agent** (Java, Android) : tourne sur chaque casque, remonte batterie, Wi-Fi, application en cours et port du casque, et exécute les commandes. Une petite activité native OpenXR pilote les manettes.
- **Serveur** : FastAPI avec SQLite et connexion par JWT. Il sait quels casques sont en ligne et journalise chaque commande avec son résultat (réussite, erreur, délai dépassé).
- **Messagerie** : Mosquitto, un serveur de messages MQTT, joint en WebSocket sécurisé sur le port 443.
- **Diffusion** : WebRTC (aiortc côté serveur). Un relais TURN (coturn) transporte le flux quand la connexion directe est bloquée.
- **Passerelle HMS** : Node.js et Playwright lisent le nom et le groupe de chaque casque dans la console web de HMS.
- **Tableau de bord** : grille GridStack ; interface en français. Déploiement avec Docker derrière Traefik.

## État

- **Utilisé** en cours de septembre à octobre 2026 : 17 casques avec l'agent, sur 38 gérés dans HMS.
- **Depuis le 6 novembre 2026**, le serveur tourne sur le réseau de l'école. Les casques et la passerelle HMS n'y sont pas encore reliés (mise à jour de l'agent à venir), et la diffusion y demande un relais TURN.
- **Limite connue.** Un casque en veille profonde ou éteint ne peut pas être réveillé à distance ; HMS ne le peut pas non plus.

## Auteur

Conçu et développé par **Anthony Hunt** · [Fiche du projet](https://ingevision.cloud/?p=questfleet) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196/) · [GitHub](https://github.com/anthohunt)

© 2026 Anthony Hunt. Tous droits réservés : texte, animation et schéma ne peuvent être réutilisés sans autorisation.
