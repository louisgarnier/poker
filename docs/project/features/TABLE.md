# TABLE - Interface de jeu à la table

## Description
Interface utilisateur de la table de poker, affichant les joueurs, les cartes, le pot et permettant les actions de jeu.

## Requirements liés

- [x] FR-09: Distribution des cartes (2 cartes privées par joueur)
- [x] FR-11: Actions joueur: Fold, Check, Call, Raise, All-in
- [x] FR-12: Affichage des cartes communes (board)
- [x] FR-13: Calcul du pot et des side pots
- [x] FR-17: Timer pour les actions des joueurs

## User Stories

### En tant que joueur à une table
- Je veux voir mes cartes et les cartes communes
- Afin de prendre mes décisions de jeu

### En tant que joueur dont c'est le tour
- Je veux pouvoir effectuer une action (fold, check, call, raise)
- Afin de participer à la partie

## Technical Specifications

### Frontend

**Components**:
- `PokerTable` - Composant principal de la table
- `PlayerSeat` - Siège d'un joueur (position, cartes, chips)
- `CommunityCards` - Les 5 cartes communes
- `PotDisplay` - Affichage du pot total et side pots
- `ActionButtons` - Boutons d'action (Fold, Check, Call, Raise)
- `RaiseSlider` - Slider pour choisir le montant du raise
- `PlayerTimer` - Timer pour l'action du joueur
- `Card` - Composant carte individuelle
- `ChipStack` - Affichage des jetons

**Pages/Routes**:
- `/table/{id}` - Page de jeu à la table

**State Management**:
- Context `TableContext` pour l'état de la table
- WebSocket connection pour les updates temps réel
- État local pour les animations

### Layout de la table

```
        [Seat 1]    [Seat 2]    [Seat 3]
    
[Seat 8]                              [Seat 4]
              [Community Cards]
                   [Pot]
[Seat 7]                              [Seat 5]

        [Seat 6]
        
        [Action Buttons] (si c'est mon tour)
```

## Implementation Plan

### Step 1: Table Layout Base
**Description**: Créer le layout de base de la table

**Tasks**:
- [ ] Créer la page /table/{id}
- [ ] Créer PokerTable component avec layout ovale
- [ ] Créer PlayerSeat component (placeholder)
- [ ] Positionner les 9 sièges autour de la table
- [ ] Style CSS/Tailwind pour l'apparence poker

**Dependencies**: LOBBY Step 4

**Deliverables**:
- Layout de table visuel

**Acceptance Criteria**:
- [ ] Table affichée avec forme ovale
- [ ] 9 positions de sièges visibles
- [ ] Responsive design

**Estimated Time**: 4-5 heures

---

### Step 2: Card Components
**Description**: Créer les composants de cartes

**Tasks**:
- [ ] Créer Card component (face visible)
- [ ] Créer CardBack component (dos de carte)
- [ ] Créer CommunityCards component (5 cartes)
- [ ] Ajouter animations de distribution
- [ ] Assets des cartes (SVG ou images)

**Dependencies**: Step 1

**Deliverables**:
- Composants de cartes réutilisables

**Acceptance Criteria**:
- [ ] Cartes affichées correctement (52 cartes)
- [ ] Animation de flip
- [ ] Dos de carte pour cartes cachées

**Estimated Time**: 3-4 heures

---

### Step 3: Player Seat Complete
**Description**: Compléter le composant PlayerSeat

**Tasks**:
- [ ] Afficher avatar et pseudo du joueur
- [ ] Afficher les 2 cartes du joueur (cachées pour les autres)
- [ ] Afficher le stack de chips
- [ ] Afficher le statut (fold, all-in, dealer, etc.)
- [ ] Indicateur du joueur actif

**Dependencies**: Step 2

**Deliverables**:
- PlayerSeat complet

**Acceptance Criteria**:
- [ ] Toutes les infos joueur visibles
- [ ] Distinction joueur actif
- [ ] Cartes cachées pour adversaires

**Estimated Time**: 3-4 heures

---

### Step 4: Pot and Chips Display
**Description**: Afficher le pot et les mises

**Tasks**:
- [ ] Créer PotDisplay component
- [ ] Créer ChipStack component
- [ ] Afficher les mises devant chaque joueur
- [ ] Afficher le pot total au centre
- [ ] Gérer les side pots

**Dependencies**: Step 3

**Deliverables**:
- Affichage complet des jetons

**Acceptance Criteria**:
- [ ] Pot visible au centre
- [ ] Mises visibles devant joueurs
- [ ] Side pots distincts

**Estimated Time**: 2-3 heures

---

### Step 5: Action Buttons
**Description**: Implémenter les boutons d'action

**Tasks**:
- [ ] Créer ActionButtons component
- [ ] Boutons Fold, Check, Call, Raise, All-in
- [ ] Créer RaiseSlider pour choisir le montant
- [ ] Désactiver les actions non valides
- [ ] Afficher le montant à call

**Dependencies**: Step 4

**Deliverables**:
- Interface d'action complète

**Acceptance Criteria**:
- [ ] Tous les boutons fonctionnels
- [ ] Actions invalides désactivées
- [ ] Slider de raise fonctionnel

**Estimated Time**: 3-4 heures

---

### Step 6: Player Timer
**Description**: Implémenter le timer d'action

**Tasks**:
- [ ] Créer PlayerTimer component
- [ ] Countdown visuel (cercle progressif)
- [ ] Sync avec le serveur
- [ ] Auto-fold si timeout

**Dependencies**: Step 5, REALTIME

**Deliverables**:
- Timer fonctionnel

**Acceptance Criteria**:
- [ ] Timer visible pour le joueur actif
- [ ] Countdown précis
- [ ] Action automatique au timeout

**Estimated Time**: 2-3 heures

---

## Testing Requirements

### Frontend Tests
- [ ] Test rendu PokerTable
- [ ] Test rendu Card avec différentes valeurs
- [ ] Test ActionButtons états
- [ ] Test PlayerTimer countdown

## Notes

- Animations fluides pour une bonne UX
- Sons optionnels (cartes, chips)
- Mode portrait mobile à considérer

---

**Related Requirements**: [ANALYZED_REQUIREMENTS.md](../requirements/ANALYZED_REQUIREMENTS.md)
