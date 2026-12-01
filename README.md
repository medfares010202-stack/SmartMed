# SmartMed – déploiement de démonstration
1. Décompresser et importer ces fichiers à la racine d'un dépôt GitHub.
2. Sur https://dashboard.render.com/ créer un Web Service et connecter le dépôt.
3. Runtime Python, plan Free, build: `pip install -r requirements.txt`, start: `gunicorn app:application --bind 0.0.0.0:$PORT`.
4. Utiliser l'URL HTTPS attribuée par Render après déploiement.
Les prix ne sont pas synchronisés en temps réel; vérifier les données et les droits de republication avant usage public à grande échelle. Ce catalogue n'est pas un outil de prescription.
