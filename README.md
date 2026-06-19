# Générateur de Certificats PDF

Une application web minimaliste en Python/Flask pour générer des certificats PDF de haute qualité (format A4 paysage) à partir du document officiel. Le système insère dynamiquement le nom du participant sans altérer le design.

## Fonctionnalités

- **Positionnement précis** : Le nom est centré exactement au niveau de la ligne prévue.
- **Auto-dimensionnement** : La taille de la police s'adapte automatiquement si le nom du participant est très long, pour éviter que le texte ne dépasse.
- **Rendu Vectoriel** : Le PDF généré conserve une qualité d'impression professionnelle. Le texte superposé reste net même en zoomant.

## Prérequis

- Python 3.9+
- Pip (gestionnaire de paquets Python)

## Installation locale

1. **Cloner ou télécharger le projet**
2. **Créer un environnement virtuel (optionnel mais recommandé) :**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Sur Windows : venv\Scripts\activate
   ```
3. **Installer les dépendances :**
   ```bash
   pip install -r requirements.txt
   ```
4. **Préparer le template et la typographie :**
   - Placez votre certificat officiel **vierge** (sans le nom "Lancinet Kaba") dans `static/certificate_template.png` (ou `.jpg`).
   - Placez la police cursive correspondant au document dans `static/fonts/certificate_font.ttf`. *(Exemple de polices similaires : Great Vibes, Alex Brush, Pinyon Script - disponibles gratuitement sur Google Fonts).*
5. **Lancer l'application :**
   ```bash
   python app.py
   ```
6. **Ouvrir le navigateur :**
   Allez sur `http://localhost:5000`

## Déploiement sur Render

Ce projet est prêt et optimisé pour Render.com, sans nécessiter de base de données.

1. Créez un nouveau **Web Service** sur Render.
2. Liez votre dépôt contenant ce projet.
3. Configuration requise sur Render :
   - **Environment** : `Python 3`
   - **Build Command** : `pip install -r requirements.txt`
   - **Start Command** : `gunicorn app:app`
4. Lancez le déploiement. L'application gèrera le téléchargement des PDF instantanément via la RAM éphémère du serveur.
