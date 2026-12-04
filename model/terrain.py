import pygame
class Terrain:
    def __init__(self, name:str, color: tuple, seuil: float,
                  adherence: float, frottement: float,  traction: float):
        self.name = name
        self.color = color 
        self.seuil = seuil
        self.adherence = adherence
        self.frottement= frottement 
        self.traction = traction

    def apply_to(self,car):
        """Donne a la voiture les proprietes de ce terrain """
        car.set_grip(self.seuil,self.adherence,self.frottement,self.traction)
    def draw(self, surface: pygame.Surface) -> None:
        """Dessine le terrain sur l'image d'une case : une couleur unie."""
        surface.fill(self.color)

class Road(Terrain):
    def __init__(self):
        super().__init__("route",(80,80,90),90,0.05,0.985,1.0)

class Grass(Terrain):
    """ Herb : facile de deraper"""
    def __init__(self):
        super().__init__("herb", (60,160,60),40,0.04,0.99,0.85)

class Dirt(Terrain):
    """ Terre : tres facile a ce derapper """
    def __init__(self):
        super().__init__("Terre",(140,90,40),25,0.03,0.993,0.8)

class Ice(Terrain):
    """Glace : faible traction, presque aucun frottement en derapage."""
    def __init__(self):
        super().__init__("glace",(170,220,240),10,0.004,0.998,0.65)

class Void(Terrain):
    """Vide : la voiture qui tombe dedans revient au dernier point de passage."""
    def __init__(self):
        super().__init__("vide",(20,20,25),0,0,0,0)
    def apply_to(self,car):
        car.respawn()
# rajute d'un terrain == mur 
class Wall(Terrain):
    """Mur: infranchissable, la voiture est arretee contre lui  """
    def __init__(self):
        """cree un mur gris fonce"""
        super().__init__("mur",(60,60,65),0,0,0,0)
    def apply_to(self, car)->None :
        """repousse la voiture a sa position precedente et l'arrete"""
        car.hit_wall()

    def draw(self, surface: pygame.surface) ->None:
        """ dessine des brique gris fonce seprees par des joints blancs"""
        surface.fill(self.color)
        size = surface.get_width()
        brick_height= size//4
        brick_width= size//2
        joint = (230,230,230)
        for i in range(4):
            y=i*brick_height
            pygame.draw.line(surface,joint,(0,y),(size, y),2)
            offset = 0 if i%2 ==0 else brick_width//2
            for x in range (offset,size,brick_width):
                pygame.draw.line(surface,joint,(x,y),(x,y+brick_height),2)
