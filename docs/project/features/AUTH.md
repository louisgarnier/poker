# AUTH - Système d'authentification et gestion utilisateurs

## Description
Système complet d'authentification permettant aux utilisateurs de s'inscrire, se connecter et gérer leur profil et solde de jetons.

## Requirements liés

- [x] FR-01: Inscription utilisateur (email/mot de passe)
- [x] FR-02: Connexion/Déconnexion
- [x] FR-03: Profil utilisateur (pseudo, avatar, statistiques)
- [x] FR-04: Gestion du solde de jetons (chips)

## User Stories

### En tant qu'utilisateur non connecté
- Je veux m'inscrire avec mon email et un mot de passe
- Afin de pouvoir accéder aux tables de poker

### En tant qu'utilisateur connecté
- Je veux voir et modifier mon profil
- Afin de personnaliser mon expérience de jeu

## Technical Specifications

### Backend

**API Endpoints**:
- `POST /api/auth/register` - Inscription nouvel utilisateur
- `POST /api/auth/login` - Connexion (retourne JWT)
- `POST /api/auth/logout` - Déconnexion
- `GET /api/users/me` - Profil utilisateur courant
- `PATCH /api/users/me` - Mise à jour profil
- `GET /api/users/me/balance` - Solde de jetons

**Database Changes**:
- Table `users`: id, email, password_hash, username, avatar_url, chips_balance, created_at, updated_at
- Table `user_stats`: user_id, hands_played, hands_won, total_winnings

**Dependencies**:
- `python-jose` - JWT tokens
- `passlib[bcrypt]` - Hash des mots de passe
- `pydantic` - Validation des données

### Frontend

**Components**:
- `LoginForm` - Formulaire de connexion
- `RegisterForm` - Formulaire d'inscription
- `UserProfile` - Affichage/édition du profil
- `BalanceDisplay` - Affichage du solde

**Pages/Routes**:
- `/login` - Page de connexion
- `/register` - Page d'inscription
- `/profile` - Page profil utilisateur

**State Management**:
- Context `AuthContext` pour l'état d'authentification
- Hook `useAuth()` pour accéder à l'utilisateur courant

## Implementation Plan

### Step 1: Database Schema
**Description**: Créer les tables utilisateurs dans PostgreSQL

**Tasks**:
- [x] Créer la table `users` avec tous les champs
- [x] Créer la table `user_stats`
- [x] Créer le script de migration
- [x] Ajouter les index (email unique)

**Dependencies**: None

**Deliverables**:
- Script SQL de migration
- Schéma de base de données fonctionnel

**Acceptance Criteria**:
- [x] Tables créées avec les bons types
- [x] Contrainte unique sur email
- [x] Migration réversible

**Status**: ✅ COMPLETED

**Estimated Time**: 2-3 heures

---

### Step 2: Authentication API
**Description**: Implémenter les endpoints d'authentification

**Tasks**:
- [x] Créer les modèles Pydantic (UserCreate, UserLogin, UserResponse)
- [x] Implémenter POST /api/auth/register
- [x] Implémenter POST /api/auth/login avec génération JWT
- [x] Implémenter la vérification du token (dependency)
- [x] Implémenter GET /api/users/me

**Dependencies**: Step 1

**Deliverables**:
- Routes d'authentification fonctionnelles
- Middleware de vérification JWT

**Acceptance Criteria**:
- [x] Peut créer un compte
- [x] Peut se connecter et recevoir un token
- [x] Token valide permet d'accéder aux routes protégées

**Status**: ✅ COMPLETED

**Estimated Time**: 4-6 heures

---

### Step 3: Frontend Auth Components
**Description**: Créer les composants et pages d'authentification

**Tasks**:
- [x] Créer AuthContext et useAuth hook
- [x] Créer LoginForm component
- [x] Créer RegisterForm component
- [x] Créer les pages /login et /register
- [x] Implémenter la persistance du token (localStorage)

**Dependencies**: Step 2

**Deliverables**:
- Composants d'authentification
- Pages fonctionnelles

**Acceptance Criteria**:
- [x] Utilisateur peut s'inscrire via le formulaire
- [x] Utilisateur peut se connecter
- [x] Session persistée après refresh

**Status**: ✅ COMPLETED

**Estimated Time**: 4-6 heures

---

### Step 4: User Profile
**Description**: Implémenter la gestion du profil utilisateur

**Tasks**:
- [x] Créer PATCH /api/users/me endpoint
- [x] Créer UserProfile component (dans lobby)
- [ ] Créer la page /profile (à faire)
- [x] Implémenter BalanceDisplay component (dans lobby)

**Dependencies**: Step 3

**Deliverables**:
- Page profil complète
- Affichage du solde

**Acceptance Criteria**:
- [x] Peut voir son profil
- [x] Peut modifier son pseudo
- [x] Solde affiché correctement

**Status**: ✅ COMPLETED

**Estimated Time**: 3-4 heures

---

## Testing Requirements

### Backend Tests
- [x] Test inscription avec données valides/invalides
- [x] Test connexion avec credentials corrects/incorrects
- [x] Test accès route protégée avec/sans token
- [x] Test mise à jour profil

**Test script**: `backend/tests/test_auth.py` - 8/8 tests passed ✅

### Frontend Tests
- [ ] Test rendu des formulaires
- [ ] Test soumission formulaires
- [ ] Test AuthContext

## Notes

- Solde initial de 10,000 jetons à l'inscription
- Tokens JWT expirent après 24h
- Refresh token à implémenter en P2

---

**Related Requirements**: [ANALYZED_REQUIREMENTS.md](../requirements/ANALYZED_REQUIREMENTS.md)
