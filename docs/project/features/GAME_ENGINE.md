# GAME_ENGINE - Moteur de jeu poker (logique serveur)

## Description
Logique serveur gérant le déroulement complet d'une partie de Texas Hold'em : distribution, tours d'enchères, gestion du pot et détermination du gagnant.

## Requirements liés

- [x] FR-09: Distribution des cartes (2 cartes privées par joueur)
- [x] FR-10: Gestion des tours d'enchères (pre-flop, flop, turn, river)
- [x] FR-11: Actions joueur: Fold, Check, Call, Raise, All-in
- [x] FR-13: Calcul du pot et des side pots
- [x] FR-14: Détermination du gagnant (évaluation des mains)
- [x] FR-15: Distribution des gains

## Technical Specifications

### Backend

**Core Classes**:

```python
class Card:
    suit: str  # hearts, diamonds, clubs, spades
    rank: str  # 2-10, J, Q, K, A

class Deck:
    cards: List[Card]
    def shuffle() -> None
    def deal(n: int) -> List[Card]

class Player:
    user_id: str
    seat: int
    chips: int
    hole_cards: List[Card]
    current_bet: int
    status: PlayerStatus  # active, folded, all_in

class GameState:
    table_id: str
    players: List[Player]
    deck: Deck
    community_cards: List[Card]
    pot: int
    side_pots: List[SidePot]
    current_bet: int
    dealer_position: int
    current_player: int
    phase: GamePhase  # preflop, flop, turn, river, showdown

class GameEngine:
    def start_hand() -> None
    def deal_hole_cards() -> None
    def deal_community_cards(count: int) -> None
    def process_action(player_id, action, amount) -> None
    def advance_phase() -> None
    def determine_winners() -> List[Winner]
    def distribute_pot() -> None
```

**API Endpoints**:
- `POST /api/tables/{id}/action` - Effectuer une action (fold, check, call, raise)
- `GET /api/tables/{id}/state` - État actuel de la partie
- `POST /api/tables/{id}/start` - Démarrer une nouvelle main

**Game Flow**:
1. **Start Hand**: Mélanger, poster blinds, distribuer 2 cartes
2. **Pre-flop**: Tour d'enchères (commence UTG)
3. **Flop**: 3 cartes communes, tour d'enchères
4. **Turn**: 1 carte commune, tour d'enchères
5. **River**: 1 carte commune, tour d'enchères
6. **Showdown**: Évaluation des mains, distribution du pot
7. **Repeat**: Déplacer le dealer, nouvelle main

## Implementation Plan

### Step 1: Core Data Structures
**Description**: Créer les classes de base du jeu

**Tasks**:
- [ ] Créer Card class avec comparaison
- [ ] Créer Deck class avec shuffle et deal
- [ ] Créer Player class
- [ ] Créer enums (Suit, Rank, PlayerStatus, GamePhase)
- [ ] Tests unitaires pour chaque classe

**Dependencies**: None

**Deliverables**:
- Module `game/models.py`

**Acceptance Criteria**:
- [ ] Deck génère 52 cartes uniques
- [ ] Shuffle est aléatoire
- [ ] Deal retire les cartes du deck

**Estimated Time**: 3-4 heures

---

### Step 2: GameState Management
**Description**: Implémenter la gestion de l'état de jeu

**Tasks**:
- [ ] Créer GameState class
- [ ] Implémenter la gestion des positions (dealer, blinds)
- [ ] Implémenter le tracking des joueurs actifs
- [ ] Implémenter la rotation du tour
- [ ] Sérialisation/désérialisation de l'état

**Dependencies**: Step 1

**Deliverables**:
- Module `game/state.py`

**Acceptance Criteria**:
- [ ] État correctement initialisé
- [ ] Rotation des positions fonctionne
- [ ] État sérialisable en JSON

**Estimated Time**: 4-5 heures

---

### Step 3: Betting Logic
**Description**: Implémenter la logique des mises

**Tasks**:
- [ ] Implémenter les blinds (small/big)
- [ ] Implémenter Fold action
- [ ] Implémenter Check action (validation)
- [ ] Implémenter Call action
- [ ] Implémenter Raise action (min raise, max raise)
- [ ] Implémenter All-in

**Dependencies**: Step 2

**Deliverables**:
- Module `game/betting.py`

**Acceptance Criteria**:
- [ ] Blinds postés correctement
- [ ] Check uniquement si aucune mise
- [ ] Call égalise la mise
- [ ] Raise respecte les minimums

**Estimated Time**: 5-6 heures

---

### Step 4: Pot Management
**Description**: Implémenter le calcul du pot et side pots

**Tasks**:
- [ ] Calculer le pot principal
- [ ] Détecter quand créer un side pot (all-in)
- [ ] Calculer les side pots correctement
- [ ] Tracker qui est éligible à chaque pot

**Dependencies**: Step 3

**Deliverables**:
- Module `game/pot.py`

**Acceptance Criteria**:
- [ ] Pot principal correct
- [ ] Side pots créés au bon moment
- [ ] Éligibilité correcte

**Estimated Time**: 4-5 heures

---

### Step 5: Game Flow Controller
**Description**: Implémenter le contrôleur de flux de jeu

**Tasks**:
- [ ] Implémenter start_hand()
- [ ] Implémenter deal_hole_cards()
- [ ] Implémenter deal_community_cards()
- [ ] Implémenter advance_phase()
- [ ] Gérer la fin de main prématurée (tous fold sauf un)
- [ ] Intégrer avec HAND_EVALUATOR pour le showdown

**Dependencies**: Step 4, HAND_EVALUATOR

**Deliverables**:
- Module `game/engine.py`

**Acceptance Criteria**:
- [ ] Main complète peut être jouée
- [ ] Transitions de phase correctes
- [ ] Gagnant déterminé correctement

**Estimated Time**: 6-8 heures

---

### Step 6: API Integration
**Description**: Exposer le game engine via l'API

**Tasks**:
- [ ] Créer POST /api/tables/{id}/action
- [ ] Créer GET /api/tables/{id}/state
- [ ] Créer POST /api/tables/{id}/start
- [ ] Valider les actions (tour du joueur, action valide)
- [ ] Intégrer avec WebSocket pour broadcast

**Dependencies**: Step 5, REALTIME

**Deliverables**:
- Routes API fonctionnelles

**Acceptance Criteria**:
- [ ] Actions traitées correctement
- [ ] État retourné sans cartes cachées des autres
- [ ] Erreurs claires pour actions invalides

**Estimated Time**: 4-5 heures

---

## Testing Requirements

### Backend Tests
- [ ] Test Deck shuffle et deal
- [ ] Test chaque action de betting
- [ ] Test calcul des side pots
- [ ] Test flow complet d'une main
- [ ] Test cas limites (all-in, heads-up)

## Notes

- L'état du jeu doit être stocké en mémoire (Redis pour la prod)
- Les cartes des adversaires ne sont jamais envoyées au client
- Timeout de 30 secondes par action par défaut

---

**Related Requirements**: [ANALYZED_REQUIREMENTS.md](../requirements/ANALYZED_REQUIREMENTS.md)
