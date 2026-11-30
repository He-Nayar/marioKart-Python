import pygame
from model.car import Car

class LightKart(Car):
    """Kart leger donc demarre tres vite et tourne serre, mais sa vitesse max est plus basse"""

    NAME = "Leger" # nom affiche dans le menu*

    def __init__(self, start_col: int, start_row: int, color: tuple):
        """Cree un kart leger une Car avec ses propres valeurs"""
        super().__init__(start_col, start_row, color)
        self.acceleration = 0.07 # demarre plus vite
        self.maniabilite = 0.025 # tourne plus serre
        self.frottement_air = 0.97  # plus sensible a l'air
    
    def build_sprite(self) -> pygame.Surface:
        """Design du kart leger petit et fin, avec une bande blanche"""
        longueur, largeur = 40, 22
        surf = pygame.Surface((longueur, largeur), pygame.SRCALPHA)
        pygame.draw.rect(surf, self.color, (0, 0, longueur, largeur), border_radius=6)   # carrosserie
        pygame.draw.rect(surf, (255, 255, 255), (0, largeur // 2 - 2, longueur, 4))      # bande blanche
        pygame.draw.rect(surf, (255, 255, 0), (longueur - 8, 0, 8, largeur))            # nez jaune
        return surf


class MediumKart(Car):
    """Kart moyen equilibre entre acceleration, maniabilite et vitesse max"""

    NAME = "Moyen"

    def __init__(self, start_col: int, start_row: int, color: tuple):
        """Cree un kart moyen une Car avec les valeurs de reference"""
        super().__init__(start_col, start_row, color)
        self.acceleration = 0.05
        self.maniabilite = 0.02
        self.frottement_air = 0.98

    def build_sprite(self) -> pygame.Surface:
        """Design du kart moyen taille normale, avec un aileron noir a l'arriere"""
        longueur, largeur = 50, 30
        surf = pygame.Surface((longueur, largeur), pygame.SRCALPHA)
        pygame.draw.rect(surf, self.color, (0, 0, longueur, largeur), border_radius=5)   # carrosserie
        pygame.draw.rect(surf, (20, 20, 20), (0, 0, 6, largeur))                        # aileron noir
        pygame.draw.rect(surf, (255, 255, 0), (longueur - 10, 0, 10, largeur))          # nez jaune
        return surf


class HeavyKart(Car):
    """Kart lourd qui est lent a demarrer et tourne large, mais va le plus vite en ligne droite"""

    NAME = "Lourd"

    def __init__(self, start_col: int, start_row: int, color: tuple):
        """Cree un kart lourd une Car avec ses propres valeurs"""
        super().__init__(start_col, start_row, color)
        self.acceleration = 0.035     # demarre lentement
        self.maniabilite = 0.016      # tourne plus large
        self.frottement_air = 0.988   # moins sensible a l'air (vitesse max plus haute)

    def build_sprite(self) -> pygame.Surface:
        """Design du kart lourd  gros, entoure d'un pare-chocs gris"""
        longueur, largeur = 58, 36
        surf = pygame.Surface((longueur, largeur), pygame.SRCALPHA)
        pygame.draw.rect(surf, (70, 70, 70), (0, 0, longueur, largeur), border_radius=4)         # pare-chocs
        pygame.draw.rect(surf, self.color, (4, 4, longueur - 8, largeur - 8), border_radius=3)  # carrosserie
        pygame.draw.rect(surf, (255, 255, 0), (longueur - 12, 4, 8, largeur - 8))               # nez jaune
        return surf
    
KARTS = [LightKart, MediumKart, HeavyKart]