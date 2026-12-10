# LearningFlow

Lab personnel de formation aux outils MLOps / ML : des petits projets **indépendants**, chacun concentré sur une technologie ou un pattern (agents LLM, AutoML, MLflow, DDD, ROS1...). Ce sont des démos d'apprentissage, pas des systèmes de production.

> Historique : cette page annonçait FastAPI + React + Kubernetes pour l'ensemble du repo — c'était aspirationnel. Le stack réel est détaillé par projet ci-dessous (FastAPI/K8s ne concernent que `robot_api`, et encore partiellement).

## Projets

| Dossier | Objet | Stack / état réel |
|---|---|---|
| `agentspec/` | Agent LLM déclaratif : Chainlit UI, agent.yaml (ReAct + outils MCP), Ollama/LiteLLM, tests pytest-bdd | Python 3.13 + uv, pyagentspec/WayFlow — fonctionnel (Oct 2025) |
| `automl/` | Experiments AutoML : AutoGluon timeseries (M4) + tabular (Adult), notebooks Marimo | marimo + uv — démos ; `main.py` est un placeholder. Artefacts `AutogluonModels/` commités (à ignorer) |
| `anomaly_detection/` | Pipeline anomalie séries temporelles : IsolationForest, tracking MLflow, source TimescaleDB | scikit-learn/polars/MLflow — scaffold (credentials et tables placeholders non remplis) |
| `robot_api/` | API de pilotage de bras robotique orientée prod : DDD (domain/application/infrastructure), K8s (Pulumi), CI GitLab | Le seul projet « aspirant production » ; **non fonctionnel** : use cases commentés, `robot_service` non défini. FastAPI + SQLAlchemy/Kafka/MinIO en intentions |
| `billing_sqlite_arango/` | CLI de sync SQLite → ArangoDB (Clients, Projets, Factures) | python-arango/sqlite3 — fonctionnel mais fragile (imports cassés hors package, creds root codées en dur, reportlab sans usage) |
| `django_soup/` | QCM : scraping HTML de banques de questions (BeautifulSoup → pandas) + app Django d'exercices | Débutant en cours : views/templates squelettes, `QCM_HTML/` contient des données brutes |
| `mbse_vcycle/` | Modélisation SysML / cycle en V avec Capella | Documentation uniquement (`project.emf`, pas de code) |
| `ros_game/` | Boilerplate ROS1 (catkin) : pub/sub, services, message defs ; pseudo-code OpenCV |Workspace tutorial — build/devel commités à tort ; ni un jeu ni un robot complet |
| `ubuntu_phone/` | « Excellometer » app UBports : capteurs Qt (accéléro/gyro), QML + backend Python via PyOtherside | Plutôt le template hello-world par défaut, ML pipeline du README non implémenté |
| `saas_portfolio/` | Site vitrine 4 pages Bootstrap/Jinja (index/about/service/contact) | Flask simple — démo starter (`debug=True`, vieux `fastAPI.zip`) |
| `unslothXOpencode/` | Doc d'infra locale : serveur Unsloth sur Windows (GGUF quantisés, contexte VRAM-fit) + client OpenCode Ubuntu via LAN | Documentation uniquement |

## Fichiers racine

- `tests.py` : générateur de squelettes de projets (ce n'est **pas** un test pytest).
- `qcm.csv`, `coding_itw.csv`, `qcm_coding_math.md` : notes d'entretien ML (QCM + exemples de code).
- `requirements.txt` : deps des premiers experiments uniquement (`mlflow`, `scikit-learn`, `polars`, `psycopg2-binary`) — non exhaustif ; les projets récents gèrent leurs deps via uv (`pyproject.toml`).

## Hygiène à prévoir

- Ignorer/déplacer les artefacts commités : `automl/AutogluonModels/`, `ros_game/build` + `devel`, images du site Django.
- Aucun CI/tests unifiés : pas de run test global possible ; seulement `agentspec/`, `anomaly_detection/` et (partiellement) `robot_api/` ont des tests.
- Credentials à centraliser : chaque projet a ses creds codés en dur ou placeholders.