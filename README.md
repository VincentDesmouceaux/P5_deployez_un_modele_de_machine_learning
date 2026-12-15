---
title: P5 ML API Futurisys
emoji: 🚀
colorFrom: blue
colorTo: indigo
sdk: docker
app_port: 7860
pinned: false
---

# 🚀 P5 — Déployez un modèle de Machine Learning

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Live-009688?logo=fastapi)](https://thecruiser-p5-ml-api-futurisys.hf.space/docs)
[![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-FFD21E?logo=huggingface)](https://huggingface.co/spaces/TheCruiser/p5-ml-api-futurisys)
[![CI/CD](https://github.com/VincentDesmouceaux/P5_deployez_un_modele_de_machine_learning/actions/workflows/ci-cd.yml/badge.svg?branch=main)](https://github.com/VincentDesmouceaux/P5_deployez_un_modele_de_machine_learning/actions/workflows/ci-cd.yml)
![Coverage](https://img.shields.io/badge/Coverage-98.58%25-brightgreen)
![Tests](https://img.shields.io/badge/Tests-31%20passed-brightgreen)
![Security](https://img.shields.io/badge/Last%20security%20check-0%20alerts-brightgreen)

API de prédiction d'attrition des collaborateurs, développée avec
FastAPI, Scikit-learn, PostgreSQL et Docker.

Le projet intègre une infrastructure MLOps et DevSecOps permettant
l'automatisation des tests, du déploiement, de la maintenance des
dépendances et des contrôles de sécurité.

---

## 🌐 Application en production

### [🚀 LANCER L'APPLICATION — SWAGGER UI](https://thecruiser-p5-ml-api-futurisys.hf.space/docs)

| Service | Accès direct |
|---|---|
| Application interactive | [Swagger UI](https://thecruiser-p5-ml-api-futurisys.hf.space/docs) |
| Documentation technique | [ReDoc](https://thecruiser-p5-ml-api-futurisys.hf.space/redoc) |
| Disponibilité | [Health Check](https://thecruiser-p5-ml-api-futurisys.hf.space/health) |
| Informations du modèle | [Model Info](https://thecruiser-p5-ml-api-futurisys.hf.space/model-info) |
| Schéma OpenAPI | [OpenAPI JSON](https://thecruiser-p5-ml-api-futurisys.hf.space/openapi.json) |
| Hébergement | [Hugging Face Spaces](https://huggingface.co/spaces/TheCruiser/p5-ml-api-futurisys) |
| Code source | [GitHub](https://github.com/VincentDesmouceaux/P5_deployez_un_modele_de_machine_learning) |
| Pipeline CI/CD | [GitHub Actions](https://github.com/VincentDesmouceaux/P5_deployez_un_modele_de_machine_learning/actions) |

L'interface Swagger permet de tester directement le modèle de
Machine Learning depuis un navigateur, sans installation locale.

---

## 📌 Sommaire

- [À propos du projet](#à-propos-du-projet)
- [Objectifs](#objectifs)
- [Architecture globale](#architecture-globale)
- [Technologies utilisées](#technologies-utilisées)
- [Structure du projet](#structure-du-projet)
- [Installation locale](#installation-locale)
- [API FastAPI](#api-fastapi)
- [Modèle de Machine Learning](#modèle-de-machine-learning)
- [PostgreSQL et traçabilité](#postgresql-et-traçabilité)
- [Docker](#docker)
- [Tests et couverture](#tests-et-couverture)
- [Architecture MLOps et DevSecOps](#architecture-mlops-et-devsecops)
- [Gestion des dépendances](#gestion-des-dépendances)
- [CI/CD](#cicd)
- [Déploiement Hugging Face](#déploiement-hugging-face)
- [Documentation technique](#documentation-technique)
- [Maintenance du modèle](#maintenance-du-modèle)
- [Commandes opérationnelles](#commandes-opérationnelles)
- [Limites connues](#limites-connues)
- [Roadmap](#roadmap)
- [Contact](#contact)

---

## À propos du projet

Ce projet s'inscrit dans le parcours Data Scientist / Machine
Learning Engineer d'OpenClassrooms.

Il consiste à industrialiser un modèle de Machine Learning
permettant d'estimer le risque d'attrition des collaborateurs
d'une entreprise fictive, Futurisys.

L'application expose le modèle prédictif à travers une API REST
documentée, testée, conteneurisée et déployée dans un environnement
cloud.

Le projet couvre plusieurs dimensions de l'ingénierie logicielle :

- Machine Learning Engineering.
- Backend Engineering.
- API REST.
- Data Engineering.
- MLOps.
- DevOps.
- DevSecOps.
- Continuous Integration.
- Continuous Deployment.
- Automated Testing.
- Dependency Management.

---

## Objectifs

- Industrialiser un modèle de classification supervisée.
- Exposer les prédictions à travers une API REST.
- Valider automatiquement les données entrantes.
- Garantir la reproductibilité de l'environnement.
- Assurer la traçabilité des prédictions.
- Automatiser les tests et le déploiement.
- Contrôler la qualité du code.
- Sécuriser l'environnement d'exécution.
- Automatiser la maintenance des dépendances.
- Détecter les vulnérabilités signalées dans les dépendances.
- Préserver la stabilité du modèle en production.

---

## Architecture globale

```mermaid
flowchart TD
    A[Utilisateur ou application cliente] --> B[Swagger UI]
    B --> C[FastAPI REST API]
    C --> D[Pydantic Validation]
    D --> E[Prediction Service]
    E --> F[Random Forest Classifier]
    G[Model Metadata] --> E
    F --> H[Prediction Response]
    H --> A
    E --> I{Prediction Logging}
    I -->|Enabled| J[SQLAlchemy]
    J --> K[PostgreSQL]
    K --> L[DBeaver]
    I -->|Disabled| M[Inference without database]
```

L'architecture sépare les responsabilités suivantes :

| Composant | Responsabilité |
|---|---|
| FastAPI | Exposition des endpoints REST |
| Pydantic | Validation des données |
| Model Service | Chargement du modèle et inférence |
| Random Forest | Classification de l'attrition |
| Prediction Log Service | Journalisation des prédictions |
| SQLAlchemy | Accès à PostgreSQL |
| PostgreSQL | Persistance et traçabilité |
| Docker | Isolation de l'environnement |
| GitHub Actions | Automatisation CI/CD |
| Dependabot | Maintenance des dépendances |
| Hugging Face | Hébergement de l'API |

---

## Technologies utilisées

| Domaine | Technologies |
|---|---|
| Langage | Python 3.11 |
| Machine Learning | Scikit-learn |
| Manipulation des données | Pandas, NumPy |
| Sérialisation | Joblib |
| API REST | FastAPI |
| Serveur ASGI | Uvicorn |
| Validation | Pydantic |
| Base de données | PostgreSQL |
| ORM et accès SQL | SQLAlchemy |
| Driver PostgreSQL | Psycopg2 |
| Tests | Pytest |
| Couverture | Pytest-cov |
| Qualité du code | Flake8 |
| Conteneurisation | Docker |
| CI/CD | GitHub Actions |
| Sécurité des dépendances | Dependabot |
| Cloud | Hugging Face Spaces |
| Documentation API | Swagger UI, ReDoc, OpenAPI |
| Visualisation SQL | DBeaver |
| Versioning | Git, GitHub |

---

## Structure du projet

```text
P5_deployez_un_modele_de_machine_learning/
│
├── .github/
│   ├── dependabot.yml
│   └── workflows/
│       ├── ci-cd.yml
│       └── dependabot-auto-merge.yml
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── schemas.py
│   └── services/
│       ├── __init__.py
│       ├── model_service.py
│       └── prediction_log_service.py
│
├── data/
│
├── db/
│   └── sql/
│       ├── 01_create_database.sql
│       ├── 02_create_tables.sql
│       ├── 03_load_dataset.sql
│       ├── 04_check_database.sql
│       ├── 05_trace_predictions.sql
│       ├── 06_create_trace_view.sql
│       └── 07_visualize_prediction_traces.sql
│
├── docs/
│   ├── api.md
│   ├── cicd_pipeline.md
│   ├── database.md
│   ├── database_schema.mmd
│   ├── engineering_standards.md
│   ├── git_workflow.md
│   └── model_loading.md
│
├── models/
│   ├── attrition_random_forest.joblib
│   └── model_metadata.json
│
├── reports/
│
├── scripts/
│   ├── generate_demo_predictions.py
│   ├── open_database_visualization.sh
│   ├── smoke_test.py
│   └── train_export_model.py
│
├── tests/
│   ├── conftest.py
│   ├── test_database_configuration.py
│   ├── test_functional_api.py
│   ├── test_health.py
│   ├── test_model_service.py
│   ├── test_prediction.py
│   ├── test_prediction_log_service.py
│   └── test_schemas.py
│
├── .dockerignore
├── .env.example
├── .flake8
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## Installation locale

### Prérequis

- Python 3.11.
- Git.
- Docker Desktop pour l'exécution conteneurisée.
- PostgreSQL pour la journalisation des prédictions.
- GitHub CLI pour les opérations de maintenance GitHub.

### Cloner le dépôt

```bash
git clone https://github.com/VincentDesmouceaux/P5_deployez_un_modele_de_machine_learning.git

cd P5_deployez_un_modele_de_machine_learning
```

### Créer un environnement virtuel

```bash
python3.11 -m venv .venv

source .venv/bin/activate
```

### Installer les dépendances

```bash
python -m pip install --upgrade pip

python -m pip install -r requirements.txt

python -m pip check
```

### Configurer l'environnement

```bash
cp .env.example .env
```

Pour une démonstration sans PostgreSQL, configurer :

```env
PREDICTION_LOGGING=false
```

### Démarrer l'application

```bash
python -m uvicorn app.main:app --reload
```

Interface locale :

- Swagger : http://127.0.0.1:8000/docs
- ReDoc : http://127.0.0.1:8000/redoc
- Health : http://127.0.0.1:8000/health
- Model Info : http://127.0.0.1:8000/model-info

---

## API FastAPI

### Endpoints disponibles

| Méthode | Endpoint | Description |
|---|---|---|
| GET | `/health` | Disponibilité du service |
| GET | `/model-info` | Métadonnées du modèle |
| POST | `/predict` | Prédiction d'attrition |
| GET | `/docs` | Interface Swagger |
| GET | `/redoc` | Documentation ReDoc |
| GET | `/openapi.json` | Spécification OpenAPI |

### Health Check

```bash
curl -fsS \
  https://thecruiser-p5-ml-api-futurisys.hf.space/health
```

Réponse :

```json
{
  "status": "ok",
  "service": "p5-ml-api",
  "version": "0.5.0"
}
```

### Informations du modèle

```bash
curl -fsS \
  https://thecruiser-p5-ml-api-futurisys.hf.space/model-info
```

Cet endpoint permet notamment de consulter :

- Le nom du modèle.
- Sa version.
- Son type.
- Sa variable cible.
- Sa description.
- Ses variables prédictives.

### Tester une prédiction

1. Ouvrir [Swagger UI](https://thecruiser-p5-ml-api-futurisys.hf.space/docs).
2. Sélectionner `POST /predict`.
3. Cliquer sur `Try it out`.
4. Utiliser ou modifier le profil fourni en exemple.
5. Cliquer sur `Execute`.
6. Consulter le résultat dans `Server response`.

### Exemple de prédiction réelle

Résultat obtenu lors des smoke tests de production du
15 décembre 2026 :

```json
{
  "prediction": 1,
  "prediction_label": "leave",
  "probability_leave": 0.8955,
  "model_name": "attrition-random-forest",
  "model_version": "0.5.0"
}
```

### Interprétation

| Champ | Valeur | Signification |
|---|---|---|
| prediction | 1 | Classe prédite : départ |
| prediction_label | leave | Risque de départ identifié |
| probability_leave | 0.8955 | Score estimé de départ |
| model_name | attrition-random-forest | Modèle utilisé |
| model_version | 0.5.0 | Version du modèle |

Le score estimé pour ce profil est de 89,55 %.

Ce score ne constitue pas une certitude de départ et ne doit
pas être interprété comme une probabilité parfaitement calibrée
sans validation spécifique de la calibration du modèle.

### Codes HTTP

| Code | Signification |
|---|---|
| 200 | Requête traitée avec succès |
| 422 | Données entrantes invalides |
| 500 | Erreur interne du serveur |

La validation des entrées repose sur les schémas Pydantic.

---

## Modèle de Machine Learning

### Caractéristiques

| Paramètre | Valeur |
|---|---|
| Algorithme | RandomForestClassifier |
| Type | Classification supervisée binaire |
| Version | 0.5.0 |
| Nombre d'observations du dataset | 1 470 |
| Variables prédictives | 30 |
| Nombre d'arbres | 300 |
| Profondeur maximale | 12 |
| Pondération des classes | balanced |
| Seuil de décision | 0.5 |
| Sérialisation | Joblib |

### Distribution des classes

| Classe | Effectif | Proportion |
|---|---:|---:|
| Stay | 1 233 | 83,88 % |
| Leave | 237 | 16,12 % |
| Total | 1 470 | 100 % |

Le dataset présente un déséquilibre entre les classes.

La pondération des classes vise à limiter l'impact de ce
déséquilibre pendant l'entraînement.

### Performances du modèle P5

| Métrique | Résultat |
|---|---:|
| Accuracy | 83,67 % |
| Precision | 48,65 % |
| Recall | 38,30 % |
| F1-score | 42,86 % |
| ROC AUC | 79,75 % |

Ces métriques correspondent à l'évaluation historique du modèle
exporté pour le projet P5.

L'accuracy doit être interprétée avec prudence en raison du
déséquilibre des classes. Le recall, la precision, le F1-score
et le ROC AUC apportent une lecture complémentaire.

Le modèle P5 ne doit pas être confondu avec d'autres variantes
optimisées ou entraînées dans les projets précédents.

### Règle de classification

```python
if probability_leave >= 0.5:
    prediction = 1
    prediction_label = "leave"
else:
    prediction = 0
    prediction_label = "stay"
```

### Chargement du modèle

Le modèle est chargé depuis :

```text
models/attrition_random_forest.joblib
```

Les métadonnées sont disponibles dans :

```text
models/model_metadata.json
```

Le chargement est mis en cache afin d'éviter une désérialisation
à chaque requête.

L'ordre des variables prédictives est déterminé à partir des
métadonnées du modèle.

---

## PostgreSQL et traçabilité

### Architecture de persistance

```mermaid
flowchart LR
    A[Prediction Request] --> B[prediction_requests]
    A --> C[Random Forest]
    C --> D[Prediction Response]
    D --> E[prediction_responses]
    B --> F[v_prediction_traces]
    E --> F
    F --> G[DBeaver]
```

### Base de données

| Élément | Nom |
|---|---|
| Database | p5_ml_api |
| Schema | ml_api |
| Table dataset | employees_dataset |
| Table requêtes | prediction_requests |
| Table réponses | prediction_responses |
| Vue de traçabilité | v_prediction_traces |

### Configuration

```env
DATABASE_URL=postgresql+psycopg2://localhost:5432/p5_ml_api
PREDICTION_LOGGING=true
```

Adapter les paramètres d'authentification PostgreSQL à
l'environnement local.

Les identifiants confidentiels ne doivent jamais être
versionnés dans Git.

### Variables d'environnement

| Variable | Description |
|---|---|
| DATABASE_URL | Connexion PostgreSQL |
| PREDICTION_LOGGING | Activation de la journalisation |

Le driver PostgreSQL est explicitement configuré avec Psycopg2.

SQLAlchemy utilise également `pool_pre_ping=True` pour vérifier
la disponibilité des connexions du pool avant utilisation.

### Mode sans base de données

```env
PREDICTION_LOGGING=false
```

Ce mode permet d'effectuer des prédictions sans dépendance à
une base PostgreSQL.

Il est utilisé pour les smoke tests Docker et la démonstration
publique Hugging Face.

### Générer des prédictions de démonstration

Après initialisation de PostgreSQL :

```bash
DEMO_LIMIT=50 python scripts/generate_demo_predictions.py
```

### Visualisation avec DBeaver

```bash
bash scripts/open_database_visualization.sh
```

Requête SQL :

```sql
SELECT *
FROM ml_api.v_prediction_traces;
```

La vue permet de rapprocher les requêtes de prédiction et leurs
réponses, notamment grâce à leur identifiant de requête.

La validation de la persistance réelle dans PostgreSQL doit être
distinguée des tests unitaires et des smoke tests sans base.

---

## Docker

### Construction de l'image

```bash
docker build --pull -t p5-ml-api:local .
```

### Exécution sans PostgreSQL

```bash
docker run -d \
  --name p5-ml-api \
  -e PREDICTION_LOGGING=false \
  -p 127.0.0.1:7860:7860 \
  p5-ml-api:local
```

### Vérifier le conteneur

```bash
docker ps

docker logs p5-ml-api

curl -fsS http://127.0.0.1:7860/health
```

### Vérifier les dépendances

```bash
docker exec p5-ml-api python -m pip check
```

### Vérifier l'utilisateur non-root

```bash
docker exec p5-ml-api \
  python -c "import os; print(os.getuid())"
```

Résultat attendu :

```text
1000
```

### Sécurisation Docker

- Image Python 3.11 slim.
- Exécution avec un utilisateur non-root.
- UID 1000.
- Vérification des dépendances pendant la construction.
- Healthcheck HTTP.
- Exclusion des fichiers sensibles avec `.dockerignore`.
- Absence de fichiers `.env` dans le contexte de construction.
- Copie ciblée du code applicatif et du modèle.
- Exécution via Uvicorn.

### Arrêter le conteneur

```bash
docker rm -f p5-ml-api
```

---

## Tests et couverture

### Exécuter les tests

```bash
python -m pytest -v
```

### Mesurer la couverture

```bash
python -m pytest \
  --cov=app \
  --cov-fail-under=95 \
  --cov-report=term-missing \
  --cov-report=html:reports/coverage_html \
  --cov-report=xml:reports/coverage.xml
```

### Dernière validation documentée

Date : 15 décembre 2026.

| Indicateur | Résultat |
|---|---:|
| Tests réussis | 31 |
| Tests échoués | 0 |
| Avertissements de dépréciation | 2 |
| Couverture globale | 98,58 % |
| Seuil minimal obligatoire | 95 % |
| Instructions couvertes | 139/141 |

### Couverture par module

| Module | Couverture |
|---|---:|
| app/database.py | 100 % |
| app/main.py | 96 % |
| app/schemas.py | 100 % |
| app/services/model_service.py | 97 % |
| app/services/prediction_log_service.py | 100 % |
| Total | 98,58 % |

### Périmètre des tests

- Disponibilité de l'API.
- Validation des schémas Pydantic.
- Chargement du modèle.
- Chargement des métadonnées.
- Inférence réelle.
- Classification binaire.
- Gestion des entrées invalides.
- Configuration PostgreSQL.
- Activation et désactivation de la journalisation.
- Services de journalisation avec dépendances simulées.

### Rapport HTML

Sur macOS :

```bash
open reports/coverage_html/index.html
```

Les rapports de couverture sont également publiés comme
artefacts GitHub Actions.

---

## Architecture MLOps et DevSecOps

```mermaid
flowchart TD
    A[Dependabot] --> B[Pull Request]
    B --> C[GitHub Actions CI]
    C --> D[Install Dependencies]
    D --> E[Pip Check]
    E --> F[Pytest]
    F --> G[Coverage Gate 95 Percent]
    G --> H[Docker Build]
    H --> I[Non-root Runtime Check]
    I --> J[Container Smoke Tests]
    J --> K{Quality Gates}
    K -->|Failure| L[Merge Blocked]
    K -->|Success| M[Selective Merge Policy]
    M --> N[Protected Main Branch]
    N --> O[Continuous Deployment]
    O --> P[Hugging Face Spaces]
    P --> Q[Production Smoke Tests]
    Q --> R[FastAPI Production API]
```

### Principes

| Principe | Implémentation |
|---|---|
| Continuous Integration | GitHub Actions |
| Continuous Deployment | Hugging Face Spaces |
| Automated Testing | Pytest |
| Quality Gate | Couverture minimale de 95 % |
| Dependency Validation | pip check |
| Dependency Monitoring | Dependabot |
| Container Security | Docker non-root |
| Branch Protection | GitHub Rulesets |
| Runtime Validation | Smoke tests |
| API Validation | Pydantic |
| Dependency Automation | Selective Auto-Merge |

---

## Gestion des dépendances

Dependabot surveille trois écosystèmes :

- Python / pip.
- Docker.
- GitHub Actions.

### Groupes de dépendances

| Groupe | Périmètre |
|---|---|
| security-updates | Correctifs de sécurité |
| api-stack | FastAPI, Pydantic, Starlette et dépendances associées |
| machine-learning-stack | Scikit-learn, NumPy, Pandas, SciPy, Joblib |
| database-stack | SQLAlchemy et Psycopg2 |
| linting-stack | Flake8, Pyflakes et dépendances associées |
| testing-stack | Pytest et outils de couverture |
| minor-and-patch | Autres mises à jour mineures et correctives |
| github-actions | Actions GitHub |

### Politique de fusion

| Catégorie | Politique |
|---|---|
| API Stack | Fusion sélective sous conditions |
| Correctifs compatibles | Fusion après validation |
| Psycopg2 | Fusion sélective sous conditions |
| Machine Learning | Validation manuelle |
| Mises à jour majeures | Validation manuelle |
| Docker | Validation manuelle |
| GitHub Actions | Validation manuelle |
| Tests en échec | Fusion bloquée |

Les mises à jour du Machine Learning nécessitent une attention
particulière en raison de la compatibilité des modèles sérialisés
avec les versions de Scikit-learn et de Joblib.

### Workflow de fusion sélective

Le workflow :

```text
.github/workflows/dependabot-auto-merge.yml
```

utilise l'événement `workflow_run`.

Il vérifie notamment :

- La réussite de la CI.
- L'identité de l'auteur Dependabot.
- La branche cible.
- Le commit testé.
- Les fichiers modifiés.
- Les versions des dépendances.
- L'appartenance des dépendances à une liste autorisée.

Le workflow privilégié ne récupère pas et n'exécute pas le code
de la Pull Request.

La fusion automatique native de GitHub a été validée sur
plusieurs Pull Requests.

Les exécutions du workflow personnalisé ont également réussi.
L'attribution d'une fusion effective à ce workflow reste à
confirmer séparément.

### Dernier contrôle de sécurité

Date : 15 décembre 2026.

| Indicateur | Résultat |
|---|---|
| Alertes Dependabot ouvertes | 0 |
| Branche main protégée | Oui |
| Contrôles CI obligatoires | Oui |
| Synchronisation avec main obligatoire | Oui |
| Fusion forcée nécessaire | Non |

L'absence d'alertes Dependabot ne garantit pas l'absence de
toute vulnérabilité dans l'application ou son environnement.

---

## CI/CD

### Workflow principal

```text
.github/workflows/ci-cd.yml
```

### Déclencheurs

- Push sur `main`.
- Push sur `develop`.
- Push sur `feature/**`.
- Pull Request vers `main` ou `develop`.
- Déclenchement manuel.

### Étapes de Continuous Integration

1. Checkout du dépôt.
2. Installation de Python 3.11.
3. Installation des dépendances.
4. Vérification avec `pip check`.
5. Exécution des tests Pytest.
6. Vérification du seuil de couverture.
7. Publication des rapports de couverture.
8. Construction de l'image Docker.
9. Vérification du runtime Python.
10. Vérification des dépendances Docker.
11. Contrôle de l'utilisateur non-root.
12. Démarrage du conteneur.
13. Tests d'inférence et de validation.
14. Collecte des logs.
15. Suppression du conteneur de test.

### Continuous Deployment

Le déploiement intervient sur la branche `main` après la
réussite des contrôles CI.

```mermaid
flowchart LR
    A[Merge to main] --> B[CI Pipeline]
    B --> C{Tests passed}
    C -->|No| D[Deployment blocked]
    C -->|Yes| E[Hugging Face Sync]
    E --> F[Docker Runtime]
    F --> G[Production Smoke Tests]
```

### Protection de main

- Pull Requests obligatoires.
- Contrôles CI obligatoires.
- Branches à jour avant fusion.
- Protection contre les suppressions.
- Protection contre les modifications non fast-forward.
- Seuil de couverture imposé par la CI.

---

## Déploiement Hugging Face

### Configuration

| Paramètre | Valeur |
|---|---|
| Space | TheCruiser/p5-ml-api-futurisys |
| SDK | Docker |
| Port | 7860 |
| Hardware | CPU Basic |
| Framework | FastAPI |
| Serveur | Uvicorn |
| Visibilité | Public |
| Runtime | Python 3.11 |

### Variable du Space

```env
PREDICTION_LOGGING=false
```

La journalisation PostgreSQL est désactivée sur le Space
de démonstration afin de permettre l'inférence sans base distante.

### Configuration GitHub Actions

| Type | Nom |
|---|---|
| Repository Secret | HF_TOKEN |
| Repository Variable | HF_SPACE_ID |

La valeur de `HF_SPACE_ID` correspond à :

```text
TheCruiser/p5-ml-api-futurisys
```

Le token Hugging Face doit rester confidentiel.

### Smoke tests de production

```bash
export SSL_CERT_FILE="$(python -m certifi)"

python scripts/smoke_test.py \
  --base-url https://thecruiser-p5-ml-api-futurisys.hf.space \
  --timeout 120
```

### Derniers résultats documentés

```text
[PASS] API health check
[PASS] Model information
       Model: attrition-random-forest
       Version: 0.5.0
       Features: 30
[PASS] OpenAPI prediction example
[PASS] Real machine learning inference
       Prediction: 1
       Label: leave
       Probability: 0.895500
[PASS] Invalid payload correctly rejected

ALL SELECTED SMOKE TESTS PASSED
```

Les smoke tests complets ont été validés en production le
15 décembre 2026.

### Mode lecture seule

```bash
python scripts/smoke_test.py \
  --base-url https://thecruiser-p5-ml-api-futurisys.hf.space \
  --timeout 120 \
  --read-only
```

Ce mode contrôle la disponibilité, les métadonnées et le schéma
OpenAPI sans envoyer de requête de prédiction.

Il est utilisé dans la vérification de production du workflow CI/CD.

---

## Documentation technique

| Document | Description |
|---|---|
| [API](docs/api.md) | Documentation des endpoints |
| [CI/CD](docs/cicd_pipeline.md) | Pipeline d'intégration et de déploiement |
| [Database](docs/database.md) | Configuration PostgreSQL |
| [Database Schema](docs/database_schema.mmd) | Schéma de la base |
| [Engineering Standards](docs/engineering_standards.md) | Standards d'ingénierie |
| [Git Workflow](docs/git_workflow.md) | Stratégie de versioning |
| [Model Loading](docs/model_loading.md) | Chargement du modèle |

---

## Maintenance du modèle

### Surveillance

La maintenance du modèle doit inclure :

- Surveillance des performances prédictives.
- Analyse de la distribution des variables.
- Détection du Data Drift.
- Détection du Concept Drift.
- Analyse des erreurs de classification.
- Contrôle du recall sur la classe minoritaire.
- Surveillance de la calibration.
- Vérification de la compatibilité des dépendances.

Ces mécanismes constituent des axes de maintenance recommandés.
Ils ne sont pas tous automatisés dans la version actuelle.

### Réentraînement

Le script d'entraînement et d'export est disponible dans :

```text
scripts/train_export_model.py
```

Avant de l'exécuter, vérifier la disponibilité du dataset
d'entraînement et les paramètres du script.

```bash
python scripts/train_export_model.py
```

### Protocole de mise à jour

1. Créer une branche dédiée.
2. Préparer et versionner les données d'entraînement.
3. Réentraîner le modèle.
4. Comparer les métriques avec la version précédente.
5. Vérifier la compatibilité des variables prédictives.
6. Mettre à jour les métadonnées.
7. Exporter le modèle.
8. Exécuter les tests.
9. Construire l'image Docker.
10. Valider l'inférence.
11. Créer une Pull Request.
12. Déployer après validation.
13. Exécuter les smoke tests de production.

### Reproductibilité

La reproductibilité repose sur :

- Le versioning Git.
- Les dépendances Python épinglées.
- La version Python 3.11.
- Le script d'entraînement.
- Les métadonnées du modèle.
- La conteneurisation Docker.
- Les tests automatisés.
- Les rapports de couverture.

Une reproductibilité stricte nécessiterait également de
versionner précisément les données, les images de base et
les artefacts d'entraînement.

---

## Commandes opérationnelles

### Démarrer l'API

```bash
python -m uvicorn app.main:app --reload
```

### Vérifier les dépendances

```bash
python -m pip check
```

### Vérifier les tests

```bash
python -m pytest --cov=app --cov-fail-under=95
```

### Vérifier les workflows

```bash
gh workflow list --all

gh run list --workflow ci-cd.yml --branch main --limit 5

gh run list --workflow dependabot-auto-merge.yml --limit 5
```

### Vérifier les Pull Requests

```bash
gh pr list --state open

gh pr list --state merged --limit 10
```

### Vérifier les alertes Dependabot

```bash
gh api 'repos/{owner}/{repo}/dependabot/alerts?state=open' \
  --paginate --slurp |
  python -c 'import json,sys; print("Open alerts:",sum(len(p) for p in json.load(sys.stdin)))'
```

### Vérification globale

```bash
(
set -e
set -o pipefail

export SSL_CERT_FILE="$(python -m certifi)"

echo "===== DEPENDENCIES ====="
python -m pip check

echo "===== TESTS ====="
python -m pytest --cov=app --cov-fail-under=95

echo "===== PRODUCTION ====="
python scripts/smoke_test.py \
  --base-url https://thecruiser-p5-ml-api-futurisys.hf.space \
  --timeout 120

echo "===== SECURITY ====="
gh api 'repos/{owner}/{repo}/dependabot/alerts?state=open' \
  --paginate --slurp |
  python -c 'import json,sys; print("Open alerts:",sum(len(p) for p in json.load(sys.stdin)))'

echo "===== CI/CD ====="
gh run list --workflow ci-cd.yml --branch main --limit 5

echo "===== AUTO-MERGE ====="
gh run list --workflow dependabot-auto-merge.yml --limit 5

echo "===== GIT ====="
git status

echo "===== ALL VALIDATIONS PASSED ====="
)
```

---

## Limites connues

- Le dataset présente un déséquilibre des classes.
- Le recall de la classe minoritaire reste perfectible.
- Les scores prédictifs ne sont pas nécessairement calibrés.
- La journalisation PostgreSQL est désactivée sur Hugging Face.
- L'intégration PostgreSQL réelle doit être validée séparément.
- Certaines dépendances présentent des incompatibilités de versions.
- Les mises à jour ML nécessitent une validation spécifique.
- Deux avertissements de dépréciation ont été observés dans
  l'environnement de test.
- Le monitoring automatique du Data Drift n'est pas encore implémenté.
- Le monitoring automatique du Concept Drift n'est pas encore implémenté.
- L'API publique constitue un environnement de démonstration.
- Aucun frontend graphique indépendant de Swagger n'est fourni.
- Les prédictions ne doivent pas être utilisées comme seul critère
  de décision concernant un collaborateur.

Ne pas transmettre de données personnelles réelles à l'API
publique de démonstration.

---

## Roadmap

### Fonctionnalités validées

- [x] Modèle Random Forest.
- [x] Sérialisation du modèle.
- [x] API FastAPI.
- [x] Validation Pydantic.
- [x] Documentation Swagger.
- [x] Documentation ReDoc.
- [x] Services de journalisation PostgreSQL.
- [x] Tests unitaires.
- [x] Tests fonctionnels.
- [x] Couverture supérieure à 95 %.
- [x] Conteneurisation Docker.
- [x] Exécution Docker non-root.
- [x] Docker Healthcheck.
- [x] Pipeline CI/CD.
- [x] Protection de la branche main.
- [x] Déploiement Hugging Face.
- [x] Surveillance Dependabot.
- [x] Fusion automatique native GitHub.
- [x] Workflow de fusion sélective configuré.
- [x] Smoke tests Docker.
- [x] Smoke tests complets en production.

### Évolutions

- [ ] Validation d'intégration PostgreSQL réelle.
- [ ] Confirmation d'une fusion par le workflow sélectif personnalisé.
- [ ] Migration des dépendances de test dépréciées.
- [ ] Model Registry.
- [ ] MLflow Tracking.
- [ ] Monitoring du Data Drift.
- [ ] Monitoring du Concept Drift.
- [ ] Monitoring des performances prédictives.
- [ ] Calibration des probabilités.
- [ ] Authentification de l'API.
- [ ] Rate Limiting.
- [ ] Analyse de sécurité des images Docker.
- [ ] Software Bill of Materials (SBOM).
- [ ] Stratégie automatisée de rollback.
- [ ] Tests de charge.
- [ ] Versioning avancé des modèles.

---

## Contact

**Vincent Desmouceaux**

Data Science · Machine Learning Engineering · Software Engineering
· MLOps · DevSecOps

- [GitHub](https://github.com/VincentDesmouceaux)
- [Portfolio](https://vd-portfolio.netlify.app/)
- [Application en production](https://thecruiser-p5-ml-api-futurisys.hf.space/docs)
- [Hugging Face](https://huggingface.co/TheCruiser)

---

*OpenClassrooms — P5 : Déployez un modèle de Machine Learning.*

*Dernière mise à jour : 15 décembre 2026.*
