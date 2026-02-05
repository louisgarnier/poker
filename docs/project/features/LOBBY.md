# LOBBY - Gestion des tables et navigation

## Description
Interface permettant aux utilisateurs de voir les tables disponibles, en créer de nouvelles et rejoindre des parties existantes.

## Requirements liés

- [x] FR-05: Afficher la liste des tables disponibles
- [x] FR-06: Créer une nouvelle table (paramètres: blinds, nombre de joueurs max)
- [x] FR-07: Rejoindre une table existante
- [x] FR-08: Quitter une table

## User Stories

### En tant qu'utilisateur connecté
- Je veux voir la liste des tables disponibles
- Afin de choisir une partie à rejoindre

### En tant qu'utilisateur connecté
- Je veux créer ma propre table avec mes paramètres
- Afin de jouer avec les règles que je préfère

## Technical Specifications

### Backend

**API Endpoints**:
- `GET /api/tables` - Liste des tables (avec filtres)
- `POST /api/tables` - Créer une nouvelle table
- `GET /api/tables/{id}` - Détails d'une table
- `POST /api/tables/{id}/join` - Rejoindre une table
- `POST /api/tables/{id}/leave` - Quitter une table
- `DELETE /api/tables/{id}` - Supprimer une table (créateur uniquement)

**Database Changes**:
- Table `tables`: id, name, creator_id, small_blind, big_blind, max_players, current_players, status (waiting/playing/finished), created_at
- Table `table_players`: table_id, user_id, seat_number, chips_at_table, joined_at

**Dependencies**:
- Aucune nouvelle dépendance

### Frontend

**Components**:
- `TableList` - Liste des tables avec filtres
- `TableCard` - Carte d'une table (preview)
- `CreateTableModal` - Modal de création de table
- `TableFilters` - Filtres (blinds, places disponibles)

**Pages/Routes**:
- `/lobby` - Page principale du lobby
- `/table/{id}` - Redirection vers la table de jeu

**State Management**:
- Query `useTables()` pour la liste des tables
- Mutation `useCreateTable()`
- Mutation `useJoinTable()`

## Implementation Plan

### Step 1: Database Schema Tables
**Description**: Créer les tables pour le lobby

**Tasks**:
- [ ] Créer la table `tables`
- [ ] Créer la table `table_players`
- [ ] Ajouter les contraintes (FK, check sur max_players)
- [ ] Créer les index

**Dependencies**: AUTH Step 1

**Deliverables**:
- Script de migration pour les tables

**Acceptance Criteria**:
- [ ] Tables créées avec relations correctes
- [ ] Contraintes fonctionnelles

**Estimated Time**: 2 heures

---

### Step 2: Tables API CRUD
**Description**: Implémenter les endpoints de gestion des tables

**Tasks**:
- [ ] Créer les modèles Pydantic (TableCreate, TableResponse, etc.)
- [ ] Implémenter GET /api/tables avec pagination et filtres
- [ ] Implémenter POST /api/tables
- [ ] Implémenter GET /api/tables/{id}
- [ ] Implémenter DELETE /api/tables/{id}

**Dependencies**: Step 1

**Deliverables**:
- CRUD complet pour les tables

**Acceptance Criteria**:
- [ ] Peut lister les tables
- [ ] Peut créer une table
- [ ] Peut voir les détails d'une table

**Estimated Time**: 3-4 heures

---

### Step 3: Join/Leave API
**Description**: Implémenter la logique pour rejoindre/quitter une table

**Tasks**:
- [ ] Implémenter POST /api/tables/{id}/join
- [ ] Vérifier places disponibles
- [ ] Déduire les chips du solde utilisateur
- [ ] Implémenter POST /api/tables/{id}/leave
- [ ] Rendre les chips au joueur

**Dependencies**: Step 2

**Deliverables**:
- Logique de join/leave fonctionnelle

**Acceptance Criteria**:
- [ ] Peut rejoindre une table avec des places
- [ ] Ne peut pas rejoindre une table pleine
- [ ] Chips correctement transférés

**Estimated Time**: 3-4 heures

---

### Step 4: Frontend Lobby
**Description**: Créer l'interface du lobby

**Tasks**:
- [ ] Créer la page /lobby
- [ ] Créer TableList component
- [ ] Créer TableCard component
- [ ] Créer TableFilters component
- [ ] Implémenter les hooks (useTables, useJoinTable)

**Dependencies**: Step 3, AUTH Step 3

**Deliverables**:
- Page lobby fonctionnelle

**Acceptance Criteria**:
- [ ] Affiche la liste des tables
- [ ] Peut filtrer les tables
- [ ] Peut cliquer pour rejoindre

**Estimated Time**: 4-5 heures

---

### Step 5: Create Table Modal
**Description**: Implémenter la création de table côté frontend

**Tasks**:
- [ ] Créer CreateTableModal component
- [ ] Formulaire avec validation (blinds, max players)
- [ ] Implémenter useCreateTable mutation
- [ ] Redirection vers la table créée

**Dependencies**: Step 4

**Deliverables**:
- Modal de création fonctionnel

**Acceptance Criteria**:
- [ ] Peut créer une table via le modal
- [ ] Validation des paramètres
- [ ] Redirection automatique

**Estimated Time**: 2-3 heures

---

## Testing Requirements

### Backend Tests
- [ ] Test CRUD tables
- [ ] Test join table (succès et échec)
- [ ] Test leave table
- [ ] Test permissions (suppression par créateur uniquement)

### Frontend Tests
- [ ] Test rendu TableList
- [ ] Test filtres
- [ ] Test CreateTableModal

## Notes

- Tables inactives depuis 1h sont automatiquement supprimées
- Minimum 2 joueurs pour démarrer une partie
- Maximum 9 joueurs par table

---

**Related Requirements**: [ANALYZED_REQUIREMENTS.md](../requirements/ANALYZED_REQUIREMENTS.md)
