# Analyzed Requirements

This document contains the rephrased, clarified, and structured requirements derived from `RAW_REQUIREMENTS.md`.

## Analysis Process

Requirements are analyzed to:
- **Clarify ambiguity** - Remove vague terms, add specifics
- **Identify dependencies** - Understand what needs to come first
- **Categorize** - Group related requirements
- **Prioritize** - Identify must-haves vs. nice-to-haves
- **Break down** - Separate complex requirements into smaller parts

---

## Requirements Overview

**Projet** : Web App de Poker en ligne (Texas Hold'em)

**Objectif principal** : Permettre aux utilisateurs de rejoindre des tables de poker et jouer des parties en temps réel contre d'autres joueurs.

---

## Categorized Requirements

### Functional Requirements

#### Authentification & Utilisateurs
- [ ] FR-01: Inscription utilisateur (email/mot de passe)
- [ ] FR-02: Connexion/Déconnexion
- [ ] FR-03: Profil utilisateur (pseudo, avatar, statistiques)
- [ ] FR-04: Gestion du solde de jetons (chips)

#### Lobby & Tables
- [ ] FR-05: Afficher la liste des tables disponibles
- [ ] FR-06: Créer une nouvelle table (paramètres: blinds, nombre de joueurs max)
- [ ] FR-07: Rejoindre une table existante
- [ ] FR-08: Quitter une table

#### Gameplay Poker (Texas Hold'em)
- [ ] FR-09: Distribution des cartes (2 cartes privées par joueur)
- [ ] FR-10: Gestion des tours d'enchères (pre-flop, flop, turn, river)
- [ ] FR-11: Actions joueur: Fold, Check, Call, Raise, All-in
- [ ] FR-12: Affichage des cartes communes (board)
- [ ] FR-13: Calcul du pot et des side pots
- [ ] FR-14: Détermination du gagnant (évaluation des mains)
- [ ] FR-15: Distribution des gains

#### Communication temps réel
- [ ] FR-16: Synchronisation en temps réel des actions (WebSocket)
- [ ] FR-17: Timer pour les actions des joueurs
- [ ] FR-18: Notifications (tour du joueur, résultat de la main)

### Non-Functional Requirements

- [ ] NFR-01: **Performance** - Latence < 100ms pour les actions de jeu
- [ ] NFR-02: **Scalabilité** - Support de plusieurs tables simultanées
- [ ] NFR-03: **Sécurité** - Cartes cachées côté serveur, anti-triche
- [ ] NFR-04: **Usabilité** - Interface intuitive, responsive (desktop/mobile)
- [ ] NFR-05: **Fiabilité** - Reconnexion automatique en cas de déconnexion

### Constraints & Assumptions

- **Stack technique** : Next.js (frontend) + FastAPI (backend) + PostgreSQL
- **Communication temps réel** : WebSocket
- **Pas d'argent réel** : Jetons virtuels uniquement (pas de régulation gambling)
- **Variante** : Texas Hold'em No-Limit uniquement pour le MVP

---

## Requirements Breakdown

### Priority 1 (Must Have) - MVP

1. Authentification basique (inscription/connexion)
2. Lobby avec liste des tables
3. Rejoindre une table
4. Gameplay complet d'une main de poker
5. Communication temps réel (WebSocket)
6. Évaluation des mains et distribution des gains

### Priority 2 (Should Have)

1. Création de tables personnalisées
2. Profil utilisateur avec statistiques
3. Timer pour les actions
4. Reconnexion automatique
5. Chat à la table

### Priority 3 (Nice to Have)

1. Tournois multi-tables
2. Classements/Leaderboard
3. Historique des mains
4. Avatars personnalisés
5. Mode spectateur

---

## Functionalities Identified

1. **AUTH** - Système d'authentification et gestion utilisateurs
2. **LOBBY** - Gestion des tables et navigation
3. **TABLE** - Interface de jeu à la table
4. **GAME_ENGINE** - Moteur de jeu poker (logique serveur)
5. **HAND_EVALUATOR** - Évaluation des mains de poker
6. **REALTIME** - Communication WebSocket temps réel

---

## Next Steps

1. Créer les fichiers de features dans `../features/` pour chaque fonctionnalité
2. Commencer par AUTH et LOBBY (fondations)
3. Implémenter GAME_ENGINE et HAND_EVALUATOR
4. Intégrer TABLE avec REALTIME

---

**Related Documents**:
- [Raw Requirements](./RAW_REQUIREMENTS.md)
- [Feature Template](./TEMPLATE.md)
- [Features Directory](../features/README.md)

