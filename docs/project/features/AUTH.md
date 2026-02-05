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
- [ ] Créer la table `users` avec tous les champs
- [ ] Créer la table `user_stats`
- [ ] Créer le script de migration
- [ ] Ajouter les index (email unique)

**Dependencies**: None

**Deliverables**:
- Script SQL de migration
- Schéma de base de données fonctionnel

**Acceptance Criteria**:
- [ ] Tables créées avec les bons types
- [ ] Contrainte unique sur email
- [ ] Migration réversible

**Estimated Time**: 2-3 heures

---

### Step 2: Authentication API
**Description**: Implémenter les endpoints d'authentification

**Tasks**:
- [ ] Créer les modèles Pydantic (UserCreate, UserLogin, UserResponse)
- [ ] Implémenter POST /api/auth/register
- [ ] Implémenter POST /api/auth/login avec génération JWT
- [ ] Implémenter la vérification du token (dependency)
- [ ] Implémenter GET /api/users/me

**Dependencies**: Step 1

**Deliverables**:
- Routes d'authentification fonctionnelles
- Middleware de vérification JWT

**Acceptance Criteria**:
- [ ] Peut créer un compte
- [ ] Peut se connecter et recevoir un token
- [ ] Token valide permet d'accéder aux routes protégées

**Estimated Time**: 4-6 heures

---

### Step 3: Frontend Auth Components
**Description**: Créer les composants et pages d'authentification

**Tasks**:
- [ ] Créer AuthContext et useAuth hook
- [ ] Créer LoginForm component
- [ ] Créer RegisterForm component
- [ ] Créer les pages /login et /register
- [ ] Implémenter la persistance du token (localStorage)

**Dependencies**: Step 2

**Deliverables**:
- Composants d'authentification
- Pages fonctionnelles

**Acceptance Criteria**:
- [ ] Utilisateur peut s'inscrire via le formulaire
- [ ] Utilisateur peut se connecter
- [ ] Session persistée après refresh

**Estimated Time**: 4-6 heures

---

### Step 4: User Profile
**Description**: Implémenter la gestion du profil utilisateur

**Tasks**:
- [ ] Créer PATCH /api/users/me endpoint
- [ ] Créer UserProfile component
- [ ] Créer la page /profile
- [ ] Implémenter BalanceDisplay component

**Dependencies**: Step 3

**Deliverables**:
- Page profil complète
- Affichage du solde

**Acceptance Criteria**:
- [ ] Peut voir son profil
- [ ] Peut modifier son pseudo
- [ ] Solde affiché correctement

**Estimated Time**: 3-4 heures

---

## Testing Requirements

### Backend Tests
- [ ] Test inscription avec données valides/invalides
- [ ] Test connexion avec credentials corrects/incorrects
- [ ] Test accès route protégée avec/sans token
- [ ] Test mise à jour profil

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
