# HAND_EVALUATOR - Évaluation des mains de poker

## Description
Module d'évaluation des mains de poker permettant de déterminer la meilleure main de 5 cartes parmi 7 (2 hole cards + 5 community cards) et de comparer les mains entre joueurs.

## Requirements liés

- [x] FR-14: Détermination du gagnant (évaluation des mains)

## Technical Specifications

### Backend

**Hand Rankings** (du plus fort au plus faible):
1. **Royal Flush** - A K Q J 10 de la même couleur
2. **Straight Flush** - 5 cartes consécutives de la même couleur
3. **Four of a Kind** - 4 cartes de même rang
4. **Full House** - 3 cartes de même rang + 2 cartes de même rang
5. **Flush** - 5 cartes de la même couleur
6. **Straight** - 5 cartes consécutives
7. **Three of a Kind** - 3 cartes de même rang
8. **Two Pair** - 2 paires
9. **One Pair** - 1 paire
10. **High Card** - Carte la plus haute

**Core Classes**:

```python
class HandRank(Enum):
    HIGH_CARD = 1
    ONE_PAIR = 2
    TWO_PAIR = 3
    THREE_OF_A_KIND = 4
    STRAIGHT = 5
    FLUSH = 6
    FULL_HOUSE = 7
    FOUR_OF_A_KIND = 8
    STRAIGHT_FLUSH = 9
    ROYAL_FLUSH = 10

class EvaluatedHand:
    rank: HandRank
    cards: List[Card]  # Les 5 cartes de la main
    kickers: List[Card]  # Cartes pour départager
    score: int  # Score numérique pour comparaison rapide

class HandEvaluator:
    def evaluate(cards: List[Card]) -> EvaluatedHand
    def compare(hand1: EvaluatedHand, hand2: EvaluatedHand) -> int
    def find_best_hand(hole_cards: List[Card], community: List[Card]) -> EvaluatedHand
    def determine_winners(players: List[Player], community: List[Card]) -> List[Player]
```

**Algorithm**:
- Générer toutes les combinaisons de 5 cartes parmi 7
- Évaluer chaque combinaison
- Retourner la meilleure

## Implementation Plan

### Step 1: Hand Detection Functions
**Description**: Implémenter les fonctions de détection de chaque type de main

**Tasks**:
- [ ] is_flush(cards) -> bool
- [ ] is_straight(cards) -> bool
- [ ] get_pairs(cards) -> List[Tuple[rank, count]]
- [ ] is_royal_flush(cards) -> bool
- [ ] is_straight_flush(cards) -> bool
- [ ] is_four_of_a_kind(cards) -> bool
- [ ] is_full_house(cards) -> bool
- [ ] is_three_of_a_kind(cards) -> bool
- [ ] is_two_pair(cards) -> bool
- [ ] is_one_pair(cards) -> bool

**Dependencies**: GAME_ENGINE Step 1 (Card class)

**Deliverables**:
- Module `game/hand_detection.py`

**Acceptance Criteria**:
- [ ] Chaque fonction détecte correctement son type
- [ ] Tests avec cas positifs et négatifs

**Estimated Time**: 4-5 heures

---

### Step 2: Hand Evaluation
**Description**: Implémenter l'évaluation complète d'une main

**Tasks**:
- [ ] Créer EvaluatedHand class
- [ ] Implémenter evaluate(cards) qui retourne le type de main
- [ ] Extraire les cartes pertinentes (ex: la paire + kickers)
- [ ] Calculer un score numérique pour comparaison

**Dependencies**: Step 1

**Deliverables**:
- Module `game/hand_evaluator.py`

**Acceptance Criteria**:
- [ ] Évalue correctement toutes les mains
- [ ] Score permet comparaison directe

**Estimated Time**: 3-4 heures

---

### Step 3: Best Hand from 7 Cards
**Description**: Trouver la meilleure main de 5 parmi 7 cartes

**Tasks**:
- [ ] Générer les 21 combinaisons de 5 cartes parmi 7
- [ ] Évaluer chaque combinaison
- [ ] Retourner la meilleure
- [ ] Optimiser si nécessaire

**Dependencies**: Step 2

**Deliverables**:
- Fonction find_best_hand()

**Acceptance Criteria**:
- [ ] Trouve toujours la meilleure main
- [ ] Performance acceptable (< 1ms)

**Estimated Time**: 2-3 heures

---

### Step 4: Hand Comparison
**Description**: Comparer deux mains pour déterminer le gagnant

**Tasks**:
- [ ] Comparer par rang de main
- [ ] Si égalité, comparer les cartes pertinentes
- [ ] Si égalité, comparer les kickers
- [ ] Gérer les égalités parfaites (split pot)

**Dependencies**: Step 3

**Deliverables**:
- Fonction compare()

**Acceptance Criteria**:
- [ ] Comparaison correcte dans tous les cas
- [ ] Égalités détectées

**Estimated Time**: 2-3 heures

---

### Step 5: Winner Determination
**Description**: Déterminer le(s) gagnant(s) parmi plusieurs joueurs

**Tasks**:
- [ ] Évaluer la main de chaque joueur
- [ ] Comparer toutes les mains
- [ ] Retourner le(s) gagnant(s)
- [ ] Gérer les égalités (plusieurs gagnants)

**Dependencies**: Step 4

**Deliverables**:
- Fonction determine_winners()

**Acceptance Criteria**:
- [ ] Gagnant correct identifié
- [ ] Split pots gérés

**Estimated Time**: 2 heures

---

## Testing Requirements

### Backend Tests
- [ ] Test chaque type de main (10 types)
- [ ] Test comparaison même type (ex: paire de rois vs paire de dames)
- [ ] Test kickers
- [ ] Test égalités
- [ ] Test best hand from 7 cards
- [ ] Test cas spéciaux (wheel straight A-2-3-4-5)

**Test Cases Examples**:
```python
# Royal Flush
assert evaluate([As, Ks, Qs, Js, 10s]).rank == ROYAL_FLUSH

# Straight with Ace low (wheel)
assert evaluate([Ah, 2c, 3d, 4s, 5h]).rank == STRAIGHT

# Full House comparison
full_house_kings = [Kh, Kd, Kc, 2s, 2h]  # KKK22
full_house_queens = [Qh, Qd, Qc, As, Ah]  # QQQAA
assert compare(full_house_kings, full_house_queens) > 0  # Kings win
```

## Notes

- Le "wheel" (A-2-3-4-5) est la plus petite suite
- L'As peut être haut ou bas dans une suite
- Performance critique car appelé au showdown

---

**Related Requirements**: [ANALYZED_REQUIREMENTS.md](../requirements/ANALYZED_REQUIREMENTS.md)
