from abc import ABC, abstractmethod

class Block(ABC):
    """Bloc pose sur une case qui agit lorsque une voiture passe dessus"""
    def __init__(self,letter: str):
        """Enregistrer la mlettre afficher sur la case """
        self.letter=letter 

    @abstractmethod
    def on_enter(self,car) -> None :
        """Effet du bloc sur la voiture"""

class StartBlock(Block):
    """ Bloc de depart : ou demarre le joueur 1 ou 2"""

    def __init__(self, player:int):
        """cree le depart du player """
        super().__init__(str(player))
        self.player=player

    def on_enter(self,car) -> None:
        """ le depart est pris comme un checkpoint"""
        car.set_checkpoint()


class CheckpointBlock(Block):
    """point de passage : la voiture memorise sa position"""
    def __init__(self, number:int):
         """cree le point de passage numero number"""
         super().__init__("C")
         self.number= number

    def on_enter(self,car):
        """on enregistre ce dernier point de passage"""
        car.set_checkpoint()

class FinishLineBlock(Block):
    """ligne d'arriver """
    def __init__(self):
        """cree une ligne d'arrivee"""
        super().__init__("F")
    def on_enter(self,car) -> None:
        """ ya rien qui passe : le comptage des tours est fait par la course"""

class BoostBlock(Block):
    """cree le block boost"""
    def __init__(self):
        super().__init__("B")

    def on_enter(self,car) -> None:
        """lancere le boost de la voiture"""
        car.boost()

class SteeringLockBlock(Block):
    """ Direction bloque jusqu'au prochain point de passage """
    def __int__(self):
        """cree un bloc de direction bloquee"""
        super().__init__("S")

    def on_enter(self, car) -> None:
        """ bloquee la direction de la voiture"""
        car.block_steering()

class BrakeLockBlock(Block):
    """ freins bloquee jusqu'au prochain point de passage"""
    def __init__(self):
        """cree un bloc de freins bloquees"""
        super().__init__("K")

    def on_enter(self, car) -> None:
        """bloque les friens"""
        car.block_brakes()

class EngineCutBlock(Block):
    """moteur coupe jusqu'au prochain point de passage"""
    def __init__(self):
        """cree un bloc de moteur coupe"""
        super().__init__("M")
    def on_enter(self, car)-> None:
        """coupe le moteur de la voiture"""
        car.cut_engine()

class ResetBlock(Block):
    """Reinistialisation : anuule les effets des blocs speciaux"""
    def __init__(self):
        """cree un bloc de reinitialisation"""
        super().__init__("X")

    def on_enter(self, car)->None:
        """annule direction bloquee, freins bloquees et moteur coupe""" 
        car.reset_effects()
           