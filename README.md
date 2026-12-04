# Mario Kart 2D – Projet POO 2026

Jeu de course de voitures en 2D pour deux joueurs sur un seul clavier, inspiré de Mario Kart et de Trackmania.
Projet de programmation orientée objet en Python, réalisé avec la bibliothèque `pygame`.

**Groupe SI** – Hellal Rayene (lot A), Mouhoub Lyna (lot B), Cherrat Lisa (lot C)

---

## 1. Installation et lancement

Prérequis : Python 3.12 (version testée avec pygame 2.6.1).

```bash
git clone https://github.com/He-Nayar/marioKart-Python.git
cd marioKart-Python
pip install -r requirements.txt
python main.py
```

Le jeu se lance depuis le dossier du projet, car les circuits sont lus dans `circuits/`.

## 2. Contenu du dépôt

- `main.py` : lance le jeu.
- `requirements.txt` : dépendance du projet (pygame 2.6.1).
- `circuits/` : les circuits en fichier texte.
- `model/`, `view/`, `controller/` : le code, organisé en MVC (détails dans la partie 7).

## 3. Déroulement d'une partie

1. **Menu principal** : `Entrée` pour jouer, `Échap` pour quitter.
2. **Choix du circuit** : `Haut` / `Bas` pour choisir, `Entrée` pour valider, `Échap` pour revenir.
3. **Choix des karts** : joueur 1 avec `Q` / `D`, joueur 2 avec `Gauche` / `Droite`, `Entrée` pour lancer la course, `Échap` pour revenir.
4. **Course** : compte à rebours 3-2-1, puis course en **3 tours**. Le chrono, les tours, l'objet détenu et les effets actifs de chaque joueur sont affichés à l'écran.
5. **Écran de fin** : affiche le gagnant et le temps. `Entrée` ou `Échap` pour revenir au menu.

## 4. Commandes en course

| Action | Joueur 1 (rouge) | Joueur 2 (bleu) |
| --- | --- | --- |
| Accélérer | `Z` (AZERTY) ou `W` (QWERTY) | `Flèche haut` |
| Freiner / reculer | `S` | `Flèche bas` |
| Tourner à gauche | `Q` (AZERTY) ou `A` (QWERTY) | `Flèche gauche` |
| Tourner à droite | `D` | `Flèche droite` |
| Utiliser l'objet | `Espace` | `Entrée` |
| Revenir au dernier point de passage | `E` | `Maj droite` |

`Échap` pendant la course revient au menu principal.

## 5. Fonctionnalités

### Fonctionnalités de base

- **Dynamique des voitures** : accélération, freinage, marche arrière, braquage, frottements de l'air, vitesse maximale, dérapage automatique quand vitesse × braquage dépasse le seuil du terrain.
- **Terrains** : route, herbe, terre, glace, chacun avec sa traction, son seuil de dérapage et son frottement en dérapage ; vide (la voiture revient à l'arrêt au dernier point de passage, l'extérieur de la carte compte comme du vide).
- **Blocs** : départs des deux joueurs, points de passage à franchir dans l'ordre, ligne d'arrivée, boost.
- **Interface** : menus, affichage du circuit, des voitures, des objets posés sur la piste, des objets détenus et des effets actifs.

### Fonctionnalités supplémentaires (SI)

- **Objets** : un bloc `?` donne un objet tiré au hasard si le joueur n'en a pas. Le tirage choisit d'abord une rareté (commun 60 %, rare 25 %, épique 10 %, légendaire 5 %), puis un objet de cette rareté.
  - Champignon (commun) : boost.
  - Banane (commun) : posée derrière la voiture, ralentit la prochaine voiture qui passe dessus.
  - Bombe (rare) : posée derrière la voiture, explose après un court délai et arrête les voitures proches.
  - Étoile (épique) : invincibilité pendant 10 secondes (banane et bombe sans effet).
  - Carapace bleue (légendaire) : fait tomber une bombe directement sur l'adversaire.
- **Personnalisation des voitures** : trois karts au choix, chacun avec ses valeurs et son design.

  | Kart | Accélération | Maniabilité | Aérodynamisme | Design |
  | --- | --- | --- | --- | --- |
  | Léger | forte (0.07) | tourne serré (0.025) | sensible à l'air (0.97) : vitesse max plus basse | petit, bande blanche |
  | Moyen | moyenne (0.05) | moyenne (0.02) | moyen (0.98) | taille normale, aileron noir |
  | Lourd | faible (0.035) | tourne large (0.016) | peu sensible à l'air (0.988) : vitesse max la plus haute | gros, pare-chocs gris |

- **Blocs à effet spécial** : direction bloquée, freins bloqués, moteur coupé, réinitialisation. Les effets durent jusqu'au prochain point de passage ou jusqu'à un bloc de réinitialisation.
- **Murs** : terrain infranchissable dessiné en briques ; la voiture qui entre dans un mur est remise à sa position précédente et arrêtée.
- **Retour au dernier point de passage** : touche `E` (joueur 1) ou `Maj droite` (joueur 2).

## 6. Les circuits

Les circuits proposés dans le menu sont listés dans `CIRCUITS` (fichier `constants.py`). Chaque circuit est un fichier texte du dossier `circuits/` : ajouter un circuit revient à ajouter un fichier et une ligne dans `CIRCUITS`, sans modifier le reste du code.

| Nom dans le menu | Fichier |
| --- | --- |
| Circuit 1 | `circuits/circuit1.txt` |
| Circuit 2 | `circuits/circuit2.txt` |
| Circuit 3 | `circuits/circuit3.txt` |
| Stade A1 | `circuits/circuit4.txt` |

### Format d'un fichier de circuit

Un fichier contient **deux grilles de 12 lignes × 16 caractères**, séparées par **une ligne vide** : d'abord les terrains, puis les blocs. Chaque caractère correspond à une case.

| Grille | Caractère | Signification |
| --- | --- | --- |
| terrains | `R` | route |
| terrains | `G` | herbe |
| terrains | `D` | terre |
| terrains | `I` | glace |
| terrains | `V` | vide |
| terrains | `W` | mur |
| blocs | `.` | aucun bloc |
| blocs | `1`, `2` | départ du joueur 1, du joueur 2 |
| blocs | `F` | ligne d'arrivée |
| blocs | `B` | boost |
| blocs | `a`, `b`, `c`… | points de passage, dans l'ordre du parcours |
| blocs | `S` | direction bloquée |
| blocs | `K` | freins bloqués |
| blocs | `M` | moteur coupé |
| blocs | `X` | réinitialisation des effets |
| blocs | `?` | bloc d'objet |

Pour qu'un circuit soit jouable : une bordure de vide ou de murs tout autour, une piste d'au moins 2 cases de large qui forme une boucle, des départs placés sur une piste qui part vers la droite (les voitures démarrent orientées vers la droite), et aucun bloc sur du vide ou un mur.

## 7. Organisation du code

Le code suit le patron **MVC** (Modèle – Vue – Contrôleur).

```
marioKart-Python/
├── main.py                  point d'entrée
├── constants.py             réglages : fenêtre, physique, couleurs, objets, liste des circuits
├── requirements.txt         dépendances (pygame)
├── circuits/                circuits en fichier texte
├── model/                   données et logique du jeu
│   ├── car.py               Car : physique, dérapage, effets subis, objets reçus
│   ├── karts.py             LightKart, MediumKart, HeavyKart (héritent de Car)
│   ├── terrain.py           Terrain et ses 6 terrains
│   ├── block.py             classe abstraite Block et ses blocs
│   ├── road_tile.py         RoadTile : une case (terrain + bloc optionnel)
│   ├── circuit.py           Circuit : grille de cases, chargement depuis un fichier
│   ├── race.py              Race et PlayerProgress : tours, ordre des points de passage, gagnant
│   ├── items.py             objets, bloc d'objet, objets posés sur la piste
│   └── game_model.py        GameModel : état du jeu et mise à jour à chaque image
├── view/
│   ├── game_view.py         GameView : menu principal, circuit, voitures
│   └── hud_view.py          HudView : choix du circuit et des karts, informations de course, écran de fin
└── controller/
    ├── game_controller.py   GameController : boucle de jeu, écrans, clavier
    └── input_handler.py     InputHandler : correspondance touches → actions pour chaque joueur
```

À chaque image, pour chaque voiture, `GameModel.update()` cherche la case sous la voiture, fait agir son terrain (`terrain.apply_to(car)`) puis son bloc (`block.on_enter(car)`), informe la course (`race.update`), puis déplace la voiture. Les objets posés sur la piste (bananes, bombes) sont ensuite mis à jour.

### Héritage et classes abstraites

| Classe parente | Abstraite | Classes filles | Ce qui change dans les filles |
| --- | --- | --- | --- |
| `Terrain` | non | `Road`, `Grass`, `Dirt`, `Ice`, `Void`, `Wall` | les valeurs ; `Void` et `Wall` redéfinissent `apply_to`, `Wall` redéfinit `draw` |
| `Block` | oui (`on_enter`) | `StartBlock`, `CheckpointBlock`, `FinishLineBlock`, `BoostBlock`, `SteeringLockBlock`, `BrakeLockBlock`, `EngineCutBlock`, `ResetBlock`, `ItemBlock` | l'effet sur la voiture |
| `Car` | non | `LightKart`, `MediumKart`, `HeavyKart` | les valeurs et le dessin (`build_sprite`) |
| `Item` | oui (`use`) | `Mushroom`, `Banana`, `Bomb`, `Star`, `BlueShell` | l'effet de l'objet |
| `TrackObject` | oui (`update`) | `PlacedBanana`, `PlacedBomb` | le comportement sur la piste |

Grâce au polymorphisme, le jeu appelle `apply_to`, `on_enter`, `use` ou `update` sans avoir besoin de savoir de quel terrain, bloc ou objet il s'agit.

## 8. Répartition du travail

| Lot | Membre | Contenu |
| --- | --- | --- |
| A – Voitures | Hellal Rayene | physique et dérapage (car.py), karts léger / moyen / lourd (karts.py), écran de choix des karts avec leurs stats, effets subis et leur affichage dans le panneau du joueur, voiture contre les murs (arrêt et pivot), retour au point de passage, deux joueurs au clavier, compte à rebours et chrono, circuits 3 et 4 (Stade A1) |
| B – Circuit | Mouhoub Lyna | terrains (`terrain.py`), blocs et blocs spéciaux (`block.py`), cases (`road_tile.py`), murs et collisions, chargement des circuits depuis un fichier texte (`circuit.py`), circuits 1 et 2, dessin du circuit |
| C – Course, objets, menus | Cherrat Lisa | course (`race.py`), objets (`items.py`), menus et affichage en course (`hud_view.py`, `game_controller.py`) |

## 9. Utilisation de l'IA

### Mouhoub Lyna – lot B

| Usage | Oui / Non | Détail |
| --- | --- | --- |
| Traduire ou expliquer le sujet | Oui | explication du sujet et du code fourni |
| Aide à la conception | Oui | conception des classes Terrain et Block, du format des fichiers de circuit |
| Écrire du code | Oui | explication de la logique, exemples de code et propositions de circuits ; j'ai adapté le code à ma façon ; aide pour corriger et tester mon code |
| Débogage | Oui | compréhension des messages d'erreur, résolution des conflits Git |
| Commentaires et docstrings | Non | écrits par moi-même |
| Diagramme de classes UML | Non | |

### Hellal Rayene – lot A

- Utilisé pour expliquer la parties sur les vecteurs et le principe de derapage et le rappel de certaines notions python ainsi que certaines commandes git
- Aide a la repartition des taches pour chaque membre du groupe
- Utilisé pour realiser le design des trois type de Karts spirit
- En une petite partie pour proposé certaines docstrings relues et reformulées par la suite
- Realisation du compte a rebours du debut de courses (code relu et tapé par moi meme et adapté)

### Cherrat Lisa – lot C

| Usage | Oui / Non | Détail |
| --- | --- | --- |
| Traduire ou expliquer le sujet | Oui | explication du sujet, du patron MVC et du code fourni, y compris le déroulement d'une image du jeu |
| Aide à la conception | Oui |  conception des classes 
| Écrire du code | Oui | le code de `race.py`, `items.py`, `hud_view.py` et du contrôleur est parti d'une base proposée par Claude ; je l'ai installé, testé en jouant, corrigé et modifié
| Débogage | Oui | compréhension des messages d'erreur (`RoadTile`, `selected_circuit`, `invincible_timer`),  installation de pygame et de Git, push GitHub |
| Commentaires et docstrings | Non | écrits par moi-même 
