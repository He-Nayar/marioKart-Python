import pygame
from constants import (
    WINDOW_WIDTH, COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL,
    COLOR_PANEL_BORDER, CIRCUITS, BOMB_RADIUS
)
from model.items import PlacedBanana, PlacedBomb
from model.karts import KARTS
from constants import CAR_COLOR_P1, CAR_COLOR_P2,WINDOW_HEIGHT, FPS


class HudView:
    """Dessine le choix du circuit, l'affichage en course (tours, objets) et l'écran de fin."""

    def __init__(self, screen: pygame.Surface):
        """Prépare les polices pour la surface d'affichage donnée."""
        self.screen = screen
        self.big_font = pygame.font.SysFont("arial", 56)
        self.font = pygame.font.SysFont("arial", 32)
        self.small_font = pygame.font.SysFont("arial", 18)

    def draw_text(self, text: str, font, color, center: tuple) -> None:
        """Écrit le texte centré sur le point center."""
        surf = font.render(text, True, color)
        self.screen.blit(surf, surf.get_rect(center=center))

    def draw_circuit_select(self, model) -> None:
        """Dessine l'écran de choix du circuit."""
        self.screen.fill(COLOR_BG)
        cx = WINDOW_WIDTH // 2
        self.draw_text("Choix du circuit", self.big_font, COLOR_ACCENT, (cx, 150))
        for i, (name, _path) in enumerate(CIRCUITS):
            rect = pygame.Rect(0, 0, 400, 60)
            rect.center = (cx, 300 + i * 90)
            selected = (i == model.selected_circuit)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            border = COLOR_ACCENT if selected else COLOR_PANEL_BORDER
            pygame.draw.rect(self.screen, border, rect, 3, border_radius=8)
            color = COLOR_ACCENT if selected else COLOR_TEXT
            self.draw_text(name, self.font, color, rect.center)
        self.draw_text("Haut / Bas : choisir     Entrée : jouer     Échap : retour",
                       self.small_font, COLOR_TEXT, (cx, 650))

    def draw_kart_select(self, model) -> None:
        """Dessine l ecran de choix du kart des deux joueurs"""
        self.screen.fill(COLOR_BG)
        cx = WINDOW_WIDTH // 2
        self.draw_text("Choix des karts", self.big_font, COLOR_ACCENT, (cx, 150))
        # valeurs max parmi tous les karts la meilleure barre sera pleine
        all_karts = [k(0, 0, CAR_COLOR_P1) for k in KARTS]
        max_acc = max(k.acceleration for k in all_karts)
        max_mani = max(k.maniabilite for k in all_karts)
        max_vit = max(k.max_speed() for k in all_karts)        
        for player in (0, 1):
            x = WINDOW_WIDTH // 4 if player == 0 else 3 * WINDOW_WIDTH // 4
            color = CAR_COLOR_P1 if player == 0 else CAR_COLOR_P2
            kart_class = KARTS[model.selected_karts[player]]
            self.draw_text(f"Joueur {player + 1}", self.font, COLOR_TEXT, (x, 260))
            rect = pygame.Rect(0, 0, 300, 220)
            rect.center = (x, 420)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_ACCENT, rect, 3, border_radius=8)
            kart = kart_class(0, 0, color)   # kart temporaire, juste pour son image
            image = pygame.transform.scale_by(kart.sprite, 2)
            self.screen.blit(image, image.get_rect(center=(x, 390)))
            self.draw_text(f"<  {kart_class.NAME}  >", self.font, COLOR_ACCENT, (x, 480))
            left = x - 130
            self.draw_stat_bar("Acceleration", kart.acceleration, max_acc, left, 555)
            self.draw_stat_bar("Maniabilite", kart.maniabilite, max_mani, left, 582)
            self.draw_stat_bar("Vitesse max", kart.max_speed(), max_vit, left, 609)            
        self.draw_text("Joueur 1 : Q / D     Joueur 2 : gauche / droite     Entree : jouer     Echap : retour",
                       self.small_font, COLOR_TEXT, (cx, 650))

    def draw_stat_bar(self, label: str, value: float, max_value: float, x: int, y: int) -> None:
        """Dessine une les stats son nom a gauche et une barre remplie selon la valeur"""
        surf = self.small_font.render(label, True, COLOR_TEXT)
        self.screen.blit(surf, surf.get_rect(midleft=(x, y)))
        fond = pygame.Rect(x + 120, y - 6, 140, 12)
        pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, fond, border_radius=4)
        largeur = int(140 * value / max_value)
        barre = pygame.Rect(x + 120, y - 6, largeur, 12)
        pygame.draw.rect(self.screen, COLOR_ACCENT, barre, border_radius=4)

    def draw_race(self, model) -> None:
        """Dessine par-dessus la course : objets posés, invincibilité, panneaux des joueurs."""
        self.draw_track_objects(model)
        for i, car in enumerate(model.cars):
            if car.invincible_timer > 0:
                pygame.draw.circle(self.screen, COLOR_ACCENT, (int(car.x), int(car.y)), 34, 3)
            x = 10 if i == 0 else WINDOW_WIDTH - 350
            self.draw_player_panel(i, car, model.race, x)
        race = model.race
        cx = WINDOW_WIDTH // 2
        # chrono en haut au milieu
        self.draw_text(race.time_text(), self.font, COLOR_TEXT, (cx, 30))
        # compte a rebours au milieu de l'ecran, puis GO pendant 1 seconde
        if race.countdown > 0:
            pygame.draw.circle(self.screen, COLOR_PANEL, (cx, WINDOW_HEIGHT // 2), 50)
            number = (race.countdown - 1) // FPS + 1
            self.draw_text(str(number), self.big_font, COLOR_ACCENT, (cx, WINDOW_HEIGHT // 2))
        elif race.frames < FPS:
            pygame.draw.circle(self.screen, COLOR_PANEL, (cx, WINDOW_HEIGHT // 2), 70)
            self.draw_text("GO !", self.big_font, COLOR_ACCENT, (cx, WINDOW_HEIGHT // 2))
           
    def draw_player_panel(self, index: int, car, race, x: int) -> None:
        """Dessine le panneau d'un joueur : numéro de tour et objet détenu et effets actifs."""
        rect = pygame.Rect(x, 6, 340, 52)
        pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=6)
        pygame.draw.rect(self.screen, car.color, rect, 2, border_radius=6)
        lap = min(race.progress[index].laps + 1, race.total_laps)
        item = car.item.name if car.item is not None else "-"
        text = f"J{index + 1}   Tour {lap}/{race.total_laps}   Objet : {item}"
        surf = self.small_font.render(text, True, COLOR_TEXT)
        self.screen.blit(surf, surf.get_rect(midleft=(x + 10, 21)))
        # deuxieme ligne : les effets actifs sur la voiture
        effects = car.active_effects()
        if effects:
            surf = self.small_font.render(" / ".join(effects), True, COLOR_ACCENT)
            self.screen.blit(surf, surf.get_rect(midleft=(x + 10, 43)))

    def draw_track_objects(self, model) -> None:
        """Dessine les bananes et les bombes posées sur la piste."""
        for obj in model.track_objects:
            pos = (int(obj.x), int(obj.y))
            if isinstance(obj, PlacedBanana):
                pygame.draw.circle(self.screen, (255, 220, 0), pos, 10)
                pygame.draw.circle(self.screen, (120, 90, 0), pos, 10, 2)
            elif isinstance(obj, PlacedBomb):
                if obj.exploded:
                    pygame.draw.circle(self.screen, (255, 80, 0), pos, BOMB_RADIUS, 4)
                else:
                    blink = obj.timer < 30 and (obj.timer // 5) % 2 == 0
                    color = (255, 0, 0) if blink else (40, 40, 40)
                    pygame.draw.circle(self.screen, color, pos, 12)
                    pygame.draw.circle(self.screen, (200, 200, 200), pos, 12, 2)

    def draw_finished(self, model) -> None:
        """Dessine l'écran de fin avec le vainqueur."""
        self.screen.fill(COLOR_BG)
        cx = WINDOW_WIDTH // 2
        winner = model.race.winner
        self.draw_text("Course terminée !", self.big_font, COLOR_ACCENT, (cx, 200))
        self.draw_text(f"Le joueur {winner + 1} gagne !", self.big_font,
                       model.cars[winner].color, (cx, 330))
        self.draw_text(f"Temps : {model.race.time_text()}", self.font, COLOR_TEXT, (cx, 420))
        self.draw_text("Entrée : retour au menu", self.font, COLOR_TEXT, (cx, 500))