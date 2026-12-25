# Rapport — MLOps Sentiment

> Remplacer les champs entre crochets et insérer les captures dans le dossier `rapport/screenshots/`.
> Chaque capture doit masquer les tokens, mots de passe, adresses privées et données personnelles.

## 1. Résumé du projet

**Objectif :** classifier automatiquement le sentiment d'un avis client en français.

**Utilisateur cible :** responsable qualité ou service client.

**Entrée :** un texte d'avis client.

**Résultat :** classe `positif`, `negatif` ou `neutre`, confiance et version du modèle.

**URL de démonstration :** `[URL cloud]`

### Capture 1 — Page d'accueil

- Action : ouvrir l'URL web.
- Résultat attendu : le formulaire de saisie est visible.
- Résultat observé : `[à compléter]`.
- Fichier : `screenshots/01-home.png`.

## 2. Données et modèle

- Source et licence des données : `[à compléter avec la source publique retenue]`.
- Version dataset : `D1`.
- Séparation : entraînement/test avec split stratifié.
- Architecture : TF-IDF + Logistic Regression.
- Version modèle : `v1`.
- Métrique principale : F1 macro `[valeur]`.
- Durée d'entraînement : `[valeur]`.
- Durée d'inférence : `[valeur]`.
- Mémoire d'inférence : `[valeur]`.

### Capture 2 — Entraînement et métriques

- Action : exécuter `python -m src.train`.
- Résultat attendu : le modèle et la fiche modèle sont générés.
- Résultat observé : `[à compléter]`.
- Fichier : `screenshots/02-training.png`.

## 3. API et application web

### Capture 3 — Prédiction valide

- Action : saisir `Le service est excellent et rapide`.
- Résultat attendu : une prédiction positive est affichée.
- Résultat observé : `[à compléter]`.
- Fichier : `screenshots/03-valid-prediction.png`.

### Capture 4 — API `/health`

- Action : appeler `GET /health`.
- Résultat attendu : HTTP 200 et `status: ok`.
- Résultat observé : `[à compléter]`.
- Fichier : `screenshots/04-health.png`.

### Capture 5 — API `/predict`

- Action : envoyer une requête JSON valide.
- Résultat attendu : sentiment, confiance et `model_version` sont retournés.
- Résultat observé : `[à compléter]`.
- Fichier : `screenshots/05-predict-api.png`.

### Capture 6 — Entrée invalide

- Action : envoyer un texte vide ou composé d'espaces.
- Résultat attendu : HTTP 400 avec un message explicite.
- Résultat observé : `[à compléter]`.
- Fichier : `screenshots/06-invalid-input.png`.

### Capture 7 — API `/model-card`

- Action : appeler `GET /model-card`.
- Résultat attendu : version, architecture, configuration, dataset et métriques.
- Résultat observé : `[à compléter]`.
- Fichier : `screenshots/07-model-card.png`.

## 4. Tests et qualité

### Capture 8 — Test échoué puis corrigé

- Action : faire échouer un test, puis appliquer la correction.
- Résultat attendu : l'échec bloque la livraison, puis tous les tests passent.
- Résultat observé : `[à compléter]`.
- Fichiers : `screenshots/08-test-failure.png`, `screenshots/09-tests-passed.png`.

### Capture 9 — Pull request et Quality Gate

- PR : `[URL de la PR]`.
- Couverture : `[valeur]`.
- Quality Gate avant correction : `refusé`.
- Quality Gate après correction : `accepté`.
- Fichier : `screenshots/10-quality-gate.png`.

## 5. Docker et livraison continue

- Commit : `[SHA]`.
- Tag image : `[tag]`.
- Digest image : `[digest]`.
- Pod exécuté : `[nom du pod]`.

### Capture 10 — Chaîne de livraison

- Action : fusionner `main` et observer GitHub Actions.
- Résultat attendu : tests, build, publication, déploiement et smoke tests réussissent.
- Résultat observé : `[à compléter]`.
- Fichier : `screenshots/11-ci-cd.png`.

## 6. Kubernetes et Terraform

### Capture 11 — Terraform

- Action : lancer `terraform plan`.
- Résultat attendu : les ressources prévues sont affichées.
- Résultat observé : `[à compléter]`.
- Fichiers : `screenshots/12-terraform-plan.png`, `screenshots/13-terraform-no-change.png`.

### Capture 12 — Remplacement d'un pod

- Action : supprimer un pod de test.
- Résultat attendu : Kubernetes crée automatiquement un nouveau pod.
- Résultat observé : `[à compléter]`.
- Fichier : `screenshots/14-pod-replacement.png`.

### Capture 13 — Déploiement et rollback

- Action : déployer une nouvelle version puis revenir à la précédente.
- Résultat attendu : l'ancienne version répond de nouveau et la prédiction fonctionne.
- Résultat observé : `[à compléter]`.
- Fichiers : `screenshots/15-deploy.png`, `screenshots/16-rollback.png`.

## 7. Réentraînement automatique — bonus

| Scénario | Données | Configuration | Version | Résultat |
|---|---|---|---|---|
| A | D2 | C1 | v2 | `[accepté/refusé]` |
| B | D2 | C2 | v3 | `[accepté/refusé]` |

### Captures attendues

- modification de la référence DVC ;
- workflow déclenché automatiquement ;
- run MLflow ;
- modèle enregistré ;
- réponse `/model-card` avant et après ;
- échec contrôlé et maintien du modèle stable.

## 8. Monitoring — bonus

- Métriques : volume, latence, erreurs.
- Règle d'alerte : au moins cinq entrées rejetées en une minute.

### Capture 14 — Alerte

- Action : envoyer cinq requêtes invalides.
- Résultat attendu : l'alerte devient active puis revient à la normale après la fenêtre.
- Résultat observé : `[à compléter]`.
- Fichiers : `screenshots/17-grafana-alert.png`, `screenshots/18-grafana-recovery.png`.

## 9. Coûts et limites

- Fournisseur cloud : `[AWS/autre]`.
- Ressources utilisées : `[à compléter]`.
- Estimation pour la démonstration : `[montant]`.
- Limites connues : dataset de démonstration, langue française, erreurs possibles sur les avis ambigus.

## 10. Reproductibilité

```powershell
git clone [URL]
cd mlops-sentiment
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m src.train
pytest -q
uvicorn app.main:app
```

