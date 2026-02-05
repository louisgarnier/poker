# REALTIME - Communication WebSocket temps réel

## Description
Système de communication bidirectionnelle en temps réel permettant la synchronisation instantanée des actions de jeu entre le serveur et tous les clients connectés à une table.

## Requirements liés

- [x] FR-16: Synchronisation en temps réel des actions (WebSocket)
- [x] FR-17: Timer pour les actions des joueurs
- [x] FR-18: Notifications (tour du joueur, résultat de la main)
- [x] NFR-01: Performance - Latence < 100ms pour les actions de jeu
- [x] NFR-05: Fiabilité - Reconnexion automatique en cas de déconnexion

## Technical Specifications

### Backend

**WebSocket Events (Server -> Client)**:
```python
# État de la table mis à jour
{
    "type": "table_state",
    "data": {
        "phase": "flop",
        "community_cards": [...],
        "pot": 150,
        "current_player": "user_123",
        "players": [...]
    }
}

# Action d'un joueur
{
    "type": "player_action",
    "data": {
        "player_id": "user_456",
        "action": "raise",
        "amount": 50
    }
}

# Nouvelles cartes distribuées
{
    "type": "cards_dealt",
    "data": {
        "your_cards": ["Ah", "Kd"],  # Seulement pour le joueur concerné
        "community_cards": ["Qs", "Jc", "10h"]
    }
}

# Résultat de la main
{
    "type": "hand_result",
    "data": {
        "winners": [{"player_id": "user_123", "amount": 300, "hand": "Full House"}],
        "showdown": [{"player_id": "user_123", "cards": ["Ah", "Kd"]}]
    }
}

# Timer update
{
    "type": "timer_update",
    "data": {
        "player_id": "user_123",
        "remaining_seconds": 25
    }
}

# Joueur rejoint/quitte
{
    "type": "player_joined",
    "data": {"player": {...}}
}

{
    "type": "player_left", 
    "data": {"player_id": "user_456"}
}
```

**WebSocket Events (Client -> Server)**:
```python
# Effectuer une action
{
    "type": "action",
    "data": {
        "action": "raise",
        "amount": 50
    }
}

# Ping pour maintenir la connexion
{
    "type": "ping"
}
```

**API Endpoints**:
- `WS /ws/table/{table_id}` - Connexion WebSocket à une table

**Dependencies**:
- `websockets` ou intégré FastAPI
- `redis` pour pub/sub entre instances (scalabilité)

### Frontend

**Components**:
- `useWebSocket` hook - Gestion de la connexion
- `useTableSync` hook - Synchronisation de l'état de la table

**State Management**:
- Reducer pour appliquer les events WebSocket à l'état local
- Queue de reconnexion automatique

## Implementation Plan

### Step 1: WebSocket Server Setup
**Description**: Configurer le serveur WebSocket avec FastAPI

**Tasks**:
- [ ] Configurer WebSocket endpoint dans FastAPI
- [ ] Implémenter la gestion des connexions
- [ ] Créer ConnectionManager pour gérer les clients
- [ ] Implémenter l'authentification WebSocket (token JWT)

**Dependencies**: AUTH Step 2

**Deliverables**:
- WebSocket endpoint fonctionnel

**Acceptance Criteria**:
- [ ] Client peut se connecter
- [ ] Authentification requise
- [ ] Connexion maintenue

**Estimated Time**: 3-4 heures

---

### Step 2: Room Management
**Description**: Gérer les "rooms" par table

**Tasks**:
- [ ] Créer TableRoom class
- [ ] Associer les connexions aux tables
- [ ] Implémenter broadcast à une table
- [ ] Gérer join/leave room

**Dependencies**: Step 1

**Deliverables**:
- Système de rooms fonctionnel

**Acceptance Criteria**:
- [ ] Messages envoyés uniquement aux joueurs de la table
- [ ] Join/leave correctement gérés

**Estimated Time**: 2-3 heures

---

### Step 3: Event Broadcasting
**Description**: Implémenter le broadcast des événements de jeu

**Tasks**:
- [ ] Définir les types d'événements (TypedDict ou Pydantic)
- [ ] Implémenter broadcast_table_state()
- [ ] Implémenter broadcast_player_action()
- [ ] Implémenter broadcast_cards_dealt() (avec filtrage)
- [ ] Implémenter broadcast_hand_result()

**Dependencies**: Step 2, GAME_ENGINE

**Deliverables**:
- Fonctions de broadcast

**Acceptance Criteria**:
- [ ] Événements envoyés au bon format
- [ ] Cartes privées filtrées par joueur

**Estimated Time**: 3-4 heures

---

### Step 4: Frontend WebSocket Hook
**Description**: Créer le hook React pour WebSocket

**Tasks**:
- [ ] Créer useWebSocket hook
- [ ] Gérer connexion/déconnexion
- [ ] Implémenter reconnexion automatique
- [ ] Parser les messages entrants
- [ ] Exposer fonction d'envoi

**Dependencies**: None (peut être fait en parallèle)

**Deliverables**:
- Hook useWebSocket

**Acceptance Criteria**:
- [ ] Connexion établie
- [ ] Reconnexion après déconnexion
- [ ] Messages reçus et parsés

**Estimated Time**: 3-4 heures

---

### Step 5: Table State Synchronization
**Description**: Synchroniser l'état de la table avec le serveur

**Tasks**:
- [ ] Créer useTableSync hook
- [ ] Créer reducer pour les événements
- [ ] Appliquer les updates à l'état local
- [ ] Gérer les conflits/resync

**Dependencies**: Step 4

**Deliverables**:
- Hook useTableSync

**Acceptance Criteria**:
- [ ] État local synchronisé
- [ ] Updates appliqués en temps réel
- [ ] Pas de désynchronisation

**Estimated Time**: 4-5 heures

---

### Step 6: Timer Synchronization
**Description**: Synchroniser le timer entre serveur et clients

**Tasks**:
- [ ] Implémenter timer côté serveur
- [ ] Broadcast timer_update régulièrement
- [ ] Sync timer côté client
- [ ] Gérer le timeout (auto-fold)

**Dependencies**: Step 5

**Deliverables**:
- Timer synchronisé

**Acceptance Criteria**:
- [ ] Timer précis (±1 seconde)
- [ ] Auto-fold au timeout
- [ ] Pas de drift

**Estimated Time**: 2-3 heures

---

## Testing Requirements

### Backend Tests
- [ ] Test connexion WebSocket
- [ ] Test authentification
- [ ] Test broadcast à une room
- [ ] Test filtrage des cartes privées

### Frontend Tests
- [ ] Test useWebSocket hook
- [ ] Test reconnexion
- [ ] Test reducer events

## Notes

- Heartbeat toutes les 30 secondes pour détecter les déconnexions
- Buffer des événements pendant la reconnexion
- Considérer Redis pub/sub pour le scaling horizontal

---

**Related Requirements**: [ANALYZED_REQUIREMENTS.md](../requirements/ANALYZED_REQUIREMENTS.md)
