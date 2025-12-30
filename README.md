## Installation rapide

1. Téléchargez et extrayez le dossier du projet sur votre ordinateur.
2. Installez Python 3.10 ou supérieur si ce n’est pas déjà fait :
   - [Télécharger Python](https://www.python.org/downloads/)
   - Pendant l’installation, cochez “Add Python to PATH” pour une utilisation immédiate.
3. Double-cliquez sur l’un des fichiers suivants selon la simulation souhaitée :
   - `lancer_modulaire.bat` : simulation modulaire complète avec visualisation graphique des scénarios.
   - `lancer_simple.bat` : simulation simple (monolithique) avec visualisation de l’évolution des véhicules.
   - Les scripts .bat installent automatiquement matplotlib si besoin.
   - Si un message indique que Python n’est pas trouvé, ajoutez le chemin de python.exe à la variable d’environnement PATH (voir plus bas dans ce fichier).
4. Observez les résultats dans la console Windows et la fenêtre graphique qui s’ouvre.

### Astuce
Si vous ne souhaitez pas modifier le PATH, vous pouvez aussi ouvrir un terminal dans le dossier du projet et exécuter :
```
py modular_cv2x_demo.py
```
ou
```
python modular_cv2x_demo.py
```
ou pour la version simple :
```
py simple_cv2x_demo.py
```
ou
```
python simple_cv2x_demo.py
```
# Auteur
Projet réalisé par Oussama Gobji
Étudiant en M2 ingénierie automobile et aéronautique

# C-V2X Emergency Brake Warning System – Simulation

## Présentation
Ce projet simule un système d’alerte de freinage d’urgence basé sur la communication C-V2X (Cellular Vehicle-to-Everything). Il propose deux modes :
- **Simulation modulaire** (`modular_cv2x_demo.py`) : architecture découpée en modules spécialisés, visualisation graphique des scénarios, alertes détaillées.
- **Simulation simple** (`simple_cv2x_demo.py`) : version monolithique, visualisation de l’évolution des positions et vitesses des véhicules.
Les deux modes permettent de tester le fonctionnement bout en bout d’un scénario d’urgence routière.

## Fonctionnalités principales
- **Détection d’urgence** : Simulation d’un freinage brutal avec génération d’un message EEBL (Emergency Electronic Brake Light).
- **Communication C-V2X** : Transmission du message d’urgence via un gestionnaire de protocole simulé.
- **Réception et analyse** : Calcul du risque de collision par le véhicule suiveur à partir du message reçu.
- **Alerte conducteur** : Déclenchement d’alertes visuelles, sonores, haptiques et actions préventives selon le niveau de risque.
- **Visualisation graphique** : Affichage automatique de graphiques matplotlib pour comparer les scénarios (modulaire) ou suivre l’évolution des véhicules (simple).
- **Scripts de lancement** : `.bat` prêts à l’emploi pour Windows, installation automatique de matplotlib si besoin.

## Modules intégrés
- `Real-time Emergency Detection and Message Generation.py` : Détection et génération du message d’urgence (mock capteurs, certificats, sécurité).
- `C-V2X Communication Protocol Implementation.py` : Transmission du message (mock communication).
- `Receiving Vehicle Processing System.py` : Réception, vérification et calcul du risque (mock capteurs suiveur).
- `Driver Warning and Vehicle Control System.py` : Gestion des alertes conducteur (mock visuel, audio, haptique, contrôle véhicule).

## Scénarios de test
La simulation exécute plusieurs scénarios pour valider le système :
- **Risque faible** : Distance élevée, aucune alerte.
- **Risque moyen** : Distance modérée, alerte visuelle d’information.
- **Risque élevé** : Distance faible, vitesse supérieure, toutes les alertes et actions de sécurité sont déclenchées.

## Lancement de la simulation
1. Assurez-vous d’avoir Python 3.10+.
2. Double-cliquez sur `lancer_modulaire.bat` ou `lancer_simple.bat` selon la simulation souhaitée.
   - Les scripts installent matplotlib automatiquement si besoin.
3. Observez les sorties console et la fenêtre graphique.
4. Pour exécuter dans un terminal ou sur d’autres systèmes, utilisez les commandes Python classiques.

## Structure du projet
```
C-V2X Emergency Brake Warning System/
│
├── Codes/
│   ├── Real-time Emergency Detection and Message Generation.py
│   ├── C-V2X Communication Protocol Implementation.py
│   ├── Receiving Vehicle Processing System.py
│   └── Driver Warning and Vehicle Control System.py
│
├── modular_cv2x_demo.py      # Simulation principale modulaire
├── simple_cv2x_demo.py       # Simulation simple (monolithique)
├── lancer_modulaire.bat      # Script Windows pour lancer la version modulaire
├── lancer_simple.bat         # Script Windows pour lancer la version simple
└── README.md                 # (ce fichier)
```

## Historique des étapes réalisées
- Lecture et adaptation de tous les modules spécialisés fournis.
- Création d’une architecture modulaire pour la simulation.
- Intégration de mocks pour remplacer les dépendances matérielles.
- Expérimentation avec différents paramètres (distance, vitesse, décélération).
- Ajout de visualisations graphiques automatiques (matplotlib) pour chaque mode.
- Création de scripts .bat pour un lancement immédiat et installation automatique des dépendances.
- Analyse et interprétation des résultats pour chaque scénario.
- Validation du fonctionnement bout en bout.

## Pour aller plus loin
- Ajouter d’autres scénarios ou paramètres personnalisés.
- Exporter les résultats (CSV, images) pour analyse ou rapport.
- Simuler des flottes de véhicules ou des scénarios plus complexes.
- Connecter à des capteurs ou systèmes réels pour des tests sur route.

---

*Projet réalisé et documenté par Oussama Gobji, étudiant en M2 ingénierie automobile et aéronautique, décembre 2025.*
