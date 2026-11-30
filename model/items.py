import math
import random
from abc import ABC, abstractmethod
from enum import Enum

from constants import (
    STAR_DURATION, BANANA_RADIUS, BANANA_ARM_DELAY, BOMB_RADIUS, BOMB_DELAY,
    BOMB_FLASH, BLUE_SHELL_DELAY, ITEM_DROP_DISTANCE, RARITY_WEIGHTS
)
from model.block import Block


class Rarity(Enum):
    """Catégories de rareté d'un objet (la valeur sert de clé dans RARITY_WEIGHTS)."""
    COMMON = "commun"
    RARE = "rare"
    EPIC = "epique"
    LEGENDARY = "legendaire"


def position_behind(car, distance: float = ITEM_DROP_DISTANCE) -> tuple[float, float]:
    """Renvoie un point situé derrière la voiture, à la distance donnée."""
    rad = math.radians(car.angle)
    return car.x - distance * math.cos(rad), car.y - distance * math.sin(rad)


# ---------- Objets que le joueur détient ----------

class Item(ABC):
    """Objet détenu par un joueur, utilisé avec Espace (J1) ou Entrée (J2)."""
    name: str = "objet"
    rarity: Rarity = Rarity.COMMON

    @abstractmethod
    def use(self, car, model) -> None:
        """Applique l'effet de l'objet (car : celui qui l'utilise, model : GameModel)."""


class Mushroom(Item):
    """Champignon : donne un boost à la voiture."""
    name = "Champignon"
    rarity = Rarity.COMMON

    def use(self, car, model) -> None:
        """Lance le boost de la voiture."""
        car.boost()


class Banana(Item):
    """Banane : posée derrière la voiture, elle ralentit la prochaine voiture qui passe."""
    name = "Banane"
    rarity = Rarity.COMMON

    def use(self, car, model) -> None:
        """Pose une banane sur la piste derrière la voiture."""
        x, y = position_behind(car)
        model.track_objects.append(PlacedBanana(x, y))


class Bomb(Item):
    """Bombe : posée derrière la voiture, elle explose et arrête les voitures proches."""
    name = "Bombe"
    rarity = Rarity.RARE

    def use(self, car, model) -> None:
        """Pose une bombe sur la piste derrière la voiture."""
        x, y = position_behind(car)
        model.track_objects.append(PlacedBomb(x, y))


class Star(Item):
    """Étoile : rend la voiture invincible pendant 10 secondes."""
    name = "Étoile"
    rarity = Rarity.EPIC

    def use(self, car, model) -> None:
        """Rend la voiture invincible."""
        car.make_invincible(STAR_DURATION)


class BlueShell(Item):
    """Carapace bleue : fait tomber une bombe directement sur l'adversaire."""
    name = "Carapace bleue"
    rarity = Rarity.LEGENDARY

    def use(self, car, model) -> None:
        """Pose une bombe à retardement court sous chaque autre voiture."""
        for other in model.cars:
            if other is not car:
                model.track_objects.append(PlacedBomb(other.x, other.y, BLUE_SHELL_DELAY))


ITEM_CLASSES = [Mushroom, Banana, Bomb, Star, BlueShell]


def random_item() -> Item:
    """Tire une catégorie selon RARITY_WEIGHTS, puis un objet de cette catégorie."""
    rarities = list(Rarity)
    weights = [RARITY_WEIGHTS[r.value] for r in rarities]
    rarity = random.choices(rarities, weights=weights)[0]
    candidates = [c for c in ITEM_CLASSES if c.rarity == rarity]
    return random.choice(candidates)()


# ---------- Bloc d'objet ----------

class ItemBlock(Block):
    """Bloc '?' : donne un objet aléatoire à la voiture qui n'en a pas."""

    def __init__(self):
        """Crée un bloc d'objet (lettre '?')."""
        super().__init__("?")

    def on_enter(self, car) -> None:
        """Donne un objet tiré au hasard si la voiture n'en possède pas déjà un."""
        if car.item is None:
            car.item = random_item()


# ---------- Objets posés sur la piste ----------

class TrackObject(ABC):
    """Objet posé sur la piste, mis à jour à chaque image jusqu'à sa disparition."""

    def __init__(self, x: float, y: float):
        """Place l'objet en (x, y), en pixels."""
        self.x = x
        self.y = y
        self.active: bool = True  # passe à False quand l'objet doit disparaître

    def distance_to(self, car) -> float:
        """Renvoie la distance entre l'objet et la voiture."""
        return math.hypot(self.x - car.x, self.y - car.y)

    @abstractmethod
    def update(self, model) -> None:
        """Met à jour l'objet pour une image (model : GameModel)."""


class PlacedBanana(TrackObject):
    """Banane au sol : ralentit la première voiture qui la touche, puis disparaît."""

    def __init__(self, x: float, y: float):
        """Crée la banane, inactive pendant BANANA_ARM_DELAY images."""
        super().__init__(x, y)
        self.arm_timer = BANANA_ARM_DELAY

    def update(self, model) -> None:
        """Ralentit la première voiture à portée et se retire."""
        if self.arm_timer > 0:
            self.arm_timer -= 1
            return
        for car in model.cars:
            if self.distance_to(car) <= BANANA_RADIUS:
                car.slow_down()
                self.active = False
                return


class PlacedBomb(TrackObject):
    """Bombe au sol : explose après un délai et arrête les voitures proches."""

    def __init__(self, x: float, y: float, delay: int = BOMB_DELAY):
        """Crée la bombe qui explosera dans delay images."""
        super().__init__(x, y)
        self.timer = delay
        self.exploded: bool = False
        self.flash = BOMB_FLASH  # images pendant lesquelles l'explosion reste affichée

    def update(self, model) -> None:
        """Décompte, explose, puis disparaît après l'affichage de l'explosion."""
        if not self.exploded:
            self.timer -= 1
            if self.timer <= 0:
                self.exploded = True
                for car in model.cars:
                    if self.distance_to(car) <= BOMB_RADIUS:
                        car.stop()
        else:
            self.flash -= 1
            if self.flash <= 0:
                self.active = False