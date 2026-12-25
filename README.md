# MLOps Sentiment

Application web de classification de sentiments pour des avis clients en français.

## Fonctionnalités

- page web `/` pour saisir un avis ;
- API `POST /predict` ;
- route `GET /health` ;
- fiche du modèle `GET /model-card` ;
- modèle TF-IDF + régression logistique entraîné localement ;
- validation des entrées et réponses HTTP 4xx explicites ;
- tests unitaires et d'intégration.

## Installation et lancement

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m src.train
uvicorn app.main:app --reload
```

Ouvrir http://127.0.0.1:8000.

## Exemple API

```powershell
Invoke-RestMethod http://127.0.0.1:8000/predict -Method Post -ContentType 'application/json' -Body '{"text":"Le produit est excellent et le service est rapide"}'
```

Une entrée vide renvoie `400` avec un message indiquant de fournir un avis non vide.

## Données et modèle

Le fichier `data/reviews.csv` est un petit jeu de démonstration versionné dans Git.
Il est séparé en entraînement et test dans `src/train.py` avec un split stratifié.
Pour la démonstration académique, il devra être remplacé ou complété par un jeu de données public d'avis clients, en conservant la source et la licence dans ce README.

La version initiale du modèle est `v1`. Les métadonnées servies par `/model-card`
sont générées depuis `model/model_card.json`.

## Tests

```powershell
pytest -q
```

## Suite MLOps

- ajouter DVC pour versionner les datasets ;
- enregistrer les expériences dans MLflow ;
- construire l'image Docker avec un tag égal au SHA Git ;
- déployer les manifests Kubernetes via Terraform ;
- exposer les métriques Prometheus et les dashboards Grafana ;
- générer le rapport PDF avec les preuves d'exécution.

