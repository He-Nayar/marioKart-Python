# import pygame
# import sys
# from constants import (
#     WINDOW_WIDTH, WINDOW_HEIGHT, FPS,
#     GameState
# )
# from model.game_model import GameModel
# from view.game_view import GameView
# from controller.input_handler import InputHandler, MAPPING_P1, MAPPING_P2

# class GameController:

#     def __init__(self):
#         self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
#         self.clock = pygame.time.Clock()
#         self.model = GameModel()
#         self.view = GameView(self.screen)
#         self.input_p1 = InputHandler(MAPPING_P1)
#         self.input_p2 = InputHandler(MAPPING_P2)
#         self.running = True

#     def run(self) -> None:
#         while self.running:
#             self.handle_events()
#             self.update()
#             self.render()
#             self.clock.tick(FPS)

#     def handle_events(self) -> None:
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 self.quit()

#             elif event.type == pygame.KEYDOWN:
#                 self.handle_keydown(event.key)

#     def handle_keydown(self, key: int) -> None:

#         state = self.model.state

#         if state == GameState.MENU:
#             self.handle_menu_key(key)

#     def handle_menu_key(self, key: int) -> None:
#         if key == pygame.K_RETURN:
#             self.model.load_circuit()
#             self.model.state = GameState.RACING
#         elif key == pygame.K_ESCAPE:
#             self.quit()

#     def update(self) -> None:
#         if self.model.state != GameState.RACING:
#             return

#         p1_input = self.input_p1.get_inputs()
#         p2_input = self.input_p2.get_inputs()
#         self.apply_input(self.model.cars[0], p1_input)
#         self.apply_input(self.model.cars[1], p2_input)
#         self.model.update()

#     def apply_input(self, car, player_input) -> None:
#         if player_input['accelerate']:
#             car.accelerate()
#         # ajout des autres touches pour les directions
#         # les noms sont dans le fichier "input_handler"
#         if player_input['brakes']:
#             car.brakes()
#         if player_input['turn_left']:
#             car.turn_left()
#         if player_input['turn_right']:
#             car.turn_right()

#     def render(self) -> None:
#         self.view.draw(self.model)

#     def quit(self) -> None:
#         self.running = False
#         pygame.quit()
#         sys.exit()

import pygame
import sys
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS,
    GameState, CIRCUITS
)
from model.game_model import GameModel
from view.game_view import GameView
from view.hud_view import HudView
from controller.input_handler import InputHandler, MAPPING_P1, MAPPING_P2
from model.karts import KARTS


class GameController:
    """Boucle principale : lit le clavier, met à jour le modèle et demande l'affichage."""

    def __init__(self):
        """Crée la fenêtre, le modèle, les vues et les gestionnaires de touches."""
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.hud = HudView(self.screen)
        self.input_p1 = InputHandler(MAPPING_P1)
        self.input_p2 = InputHandler(MAPPING_P2)
        self.running = True

    def run(self) -> None:
        """Fait tourner la boucle du jeu à FPS images par seconde."""
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self) -> None:
        """Traite la fermeture de la fenêtre et les touches appuyées."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)

    def handle_keydown(self, key: int) -> None:
        """Envoie la touche au gestionnaire de l'écran actuel."""
        state = self.model.state
        if state == GameState.MENU:
            self.handle_menu_key(key)
        elif state == GameState.CIRCUIT_SELECT:
            self.handle_circuit_key(key)
        elif state == GameState.KART_SELECT:
            self.handle_kart_key(key)            
        elif state == GameState.RACING:
            self.handle_racing_key(key)
        elif state == GameState.FINISHED:
            self.handle_finished_key(key)

    def handle_menu_key(self, key: int) -> None:
        """Menu principal : Entrée ouvre le choix du circuit, Échap quitte."""
        if key == pygame.K_RETURN:
            self.model.state = GameState.CIRCUIT_SELECT
        elif key == pygame.K_ESCAPE:
            self.quit()

    def handle_circuit_key(self, key: int) -> None:
        """Choix du circuit haut/bas change, Entree passe au choix des karts, echap revient"""
        nb = len(CIRCUITS)
        if key == pygame.K_DOWN:
            self.model.selected_circuit = (self.model.selected_circuit + 1) % nb
        elif key == pygame.K_UP:
            self.model.selected_circuit = (self.model.selected_circuit - 1) % nb
        elif key == pygame.K_RETURN:
            self.model.state = GameState.KART_SELECT
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU
    
    def handle_kart_key(self, key: int) -> None:
        """Choix des karts Q/D (joueur 1) et gauche/droite (joueur 2) changent le kart, Entree lance la course."""
        nb = len(KARTS)
        if key in (pygame.K_q, pygame.K_a):
            self.model.selected_karts[0] = (self.model.selected_karts[0] - 1) % nb
        elif key == pygame.K_d:
            self.model.selected_karts[0] = (self.model.selected_karts[0] + 1) % nb
        elif key == pygame.K_LEFT:
            self.model.selected_karts[1] = (self.model.selected_karts[1] - 1) % nb
        elif key == pygame.K_RIGHT:
            self.model.selected_karts[1] = (self.model.selected_karts[1] + 1) % nb
        elif key == pygame.K_RETURN:
            path = CIRCUITS[self.model.selected_circuit][1]
            self.model.load_circuit(path)
            self.model.state = GameState.RACING
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.CIRCUIT_SELECT
    
    def handle_racing_key(self, key: int) -> None:
        """En course : Espace (joueur 1) et Entrée (joueur 2) utilisent l'objet."""
        if key == pygame.K_SPACE:
            self.model.use_item(0)
        elif key == pygame.K_RETURN:
            self.model.use_item(1)
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU
        elif key == pygame.K_e:        # joueur 1 retour au dernier point de passage
            self.model.cars[0].respawn()
        elif key == pygame.K_RSHIFT:   # joueur 2 retour au dernier point de passage
            self.model.cars[1].respawn()

    def handle_finished_key(self, key: int) -> None:
        """Écran de fin : Entrée ou Échap ramène au menu."""
        if key in (pygame.K_RETURN, pygame.K_ESCAPE):
            self.model.state = GameState.MENU

    def update(self) -> None:
        """Applique les touches des deux joueurs aux voitures, puis met à jour le modèle."""
        if self.model.state != GameState.RACING:
            return
        p1_input = self.input_p1.get_inputs()
        p2_input = self.input_p2.get_inputs()
        if self.model.race.is_started():   # les voitures ne bougent pas pendant le 3-2-1
            self.apply_input(self.model.cars[0], p1_input)
            self.apply_input(self.model.cars[1], p2_input)        
        self.model.update()

    def apply_input(self, car, player_input) -> None:
        """Transforme les actions d'un joueur en appels sur sa voiture."""
        if player_input['accelerate']:
            car.accelerate()
        if player_input['brakes']:
            car.brakes()
        if player_input['turn_left']:
            car.turn_left()
        if player_input['turn_right']:
            car.turn_right()

    def render(self) -> None:
        """Dessine l'écran correspondant à l'état du jeu."""
        state = self.model.state
        if state == GameState.CIRCUIT_SELECT:
            self.hud.draw_circuit_select(self.model)
        elif state == GameState.KART_SELECT:
            self.hud.draw_kart_select(self.model)        
        elif state == GameState.FINISHED:
            self.hud.draw_finished(self.model)
        else:
            self.view.draw(self.model)
            if state == GameState.RACING:
                self.hud.draw_race(self.model)
        pygame.display.flip()

    def quit(self) -> None:
        """Arrête la boucle et ferme le jeu."""
        self.running = False
        pygame.quit()
        sys.exit()