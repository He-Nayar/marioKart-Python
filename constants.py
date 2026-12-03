WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

CAR_ACCELERATION = 0.05
CAR_DECELERATION = 0.07 #ajouter pour utiliser les freins et la marche arriere dans brakes
CAR_WIDTH = 30
CAR_HEIGHT = 50
FROTTEMENT = 0.98
BRAQUAGE_MAX = 30 #angle de braquage max des roues
FACTEUR_DE_ROT = 0.02 #un facteur pour ajuster la vitesse de rotation
SEUIL_DERAPAGE = 60 #si la vitesse * braqauge depasse le seuil la voiture derape
ADHERENCE_DERAPAGE = 0.05 #part de la vitesse realignee sur le nez a chaque image en derapage
SEUIL_SORTIE_DERAPAGE = 0.1    # fin du derapage si la vitesse laterale passe sous ce seuil
FROTTEMENT_DERAPAGE = 0.98
CAR_REVERSE_ACCELERATION = 0.03 # acceleration en marche arriere plus faible qu en avant

CAR_COLOR_P1 = (255, 0, 0) # couleur de la voiture du joueur 1 (rouge)
CAR_COLOR_P2 = (0, 0, 255) # couleur de la voiture du joueur 2 (bleu)

CAR_BOOST_ACCELERATION = 0.08
CAR_BOOST_DURATION = 60

TRACTION_DEFAUT = 1.0 #traction par defaut de la route qui est a 100% pour les friens et force du moteur


class GameState:
    MENU = "menu"
    CIRCUIT_SELECT = "circuit_select"
    KART_SELECT = "kart_select"
    RACING = "racing"
    FINISHED = "finished"

# --- Couleurs UI ---
COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)

# --- Lot C : course, objets, menus ---
NB_TOURS = 3                 # nombre de tours pour gagner
STAR_DURATION = 600          # invincibilité de l'étoile (10 s à 60 images/s)
SLOW_DOWN_FACTOR = 0.3       # la banane garde 30 % de la vitesse
BANANA_RADIUS = 22           # rayon de déclenchement de la banane (pixels)
BANANA_ARM_DELAY = 30        # images avant que la banane soit active
BOMB_RADIUS = 90             # rayon de l'explosion de la bombe (pixels)
BOMB_DELAY = 90              # images entre la pose et l'explosion
BOMB_FLASH = 15              # images d'affichage de l'explosion
BLUE_SHELL_DELAY = 30        # délai de la bombe lancée par la carapace bleue
ITEM_DROP_DISTANCE = 45      # distance derrière la voiture où l'objet est posé

# probabilité de tirage par catégorie d'objet
RARITY_WEIGHTS = {"commun": 60, "rare": 25, "epique": 10, "legendaire": 5}

# circuits proposés dans le menu : (nom affiché, fichier)
CIRCUITS = [
    ("Circuit 1", "circuits/circuit1.txt"),
    ("Circuit 2", "circuits/circuit2.txt"),
    ("Circuit 3", "circuits/circuit3.txt"),
    ("Stade A1", "circuits/circuit4.txt"),    
]