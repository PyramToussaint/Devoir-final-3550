# Task Manager API

Nom : Toussaint Pyram
Matricule : TOUP9510020

## Installation
pip install -r requirements.txt

## Démarrage
python -m uvicorn app.main:app --reload

## Documentation
http://127.0.0.1:8000/docs

## Amélioration personnelle

Ajout d'un champ `priority` (valeurs autorisées : `low`, `medium`, `high`,
valeur par défaut `medium`) validé par Pydantic via un `Literal`. Ce champ est
pris en charge :
- à la **création** d'une tâche (`POST /tasks`) ;
- à la **modification** d'une tâche (`PUT /tasks/{task_id}`) ;
- dans **toutes les réponses** contenant une tâche (`GET /tasks`,
  `GET /tasks/{task_id}`, `POST /tasks`, `PUT /tasks/{task_id}`,
  `DELETE /tasks/{task_id}`).

Toute valeur en dehors de `low`/`medium`/`high` est automatiquement rejetée
par FastAPI (erreur 422), ce qui démontre la validation dans Swagger.

*(Capture d'écran Swagger à ajouter ici avant la remise, montrant l'interface
et une requête avec le champ `priority`.)*

