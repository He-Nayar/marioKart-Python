from constants import NB_TOURS, FPS
from model.block import CheckpointBlock, FinishLineBlock


class PlayerProgress:
    """Avancement d'un joueur : prochain point de passage, tours faits, arrivée."""

    def __init__(self):
        """Crée un avancement vide : aucun point franchi, aucun tour."""
        self.next_checkpoint: int = 0  # numéro du prochain point à franchir
        self.laps: int = 0             # tours terminés
        self.finished: bool = False    # True quand tous les tours sont faits


class Race:
    """Déroulement de la course : ordre des points de passage, tours, gagnant."""

    def __init__(self, nb_cars: int, nb_checkpoints: int, total_laps: int = NB_TOURS):
        """Prépare la course pour nb_cars voitures et nb_checkpoints points de passage."""
        self.progress = [PlayerProgress() for _ in range(nb_cars)]
        self.nb_checkpoints = nb_checkpoints
        self.total_laps = total_laps
        self.winner: int | None = None  # indice du gagnant, None tant que personne n'a fini
        self.countdown: int = 3 * FPS   # compte a rebours avant le depart en images
        self.frames: int = 0            # chrono de la course en images

    def tick(self) -> None:
        """Avance d'une image d'abord le compte a rebours, puis le chrono"""
        if self.countdown > 0:
            self.countdown -= 1
        else:
            self.frames += 1

    def is_started(self) -> bool:
        """Renvoie True quand le compte a rebours est fini"""
        return self.countdown == 0

    def time_text(self) -> str:
        """Renvoie le temps de course en secondes'"""
        return f"{self.frames / FPS:.2f} s"
    
    @classmethod
    def from_circuit(cls, circuit, nb_cars: int) -> "Race":
        """Crée la course en comptant les points de passage distincts du circuit."""
        numbers = set()
        for row in circuit.grid:
            for tile in row:
                if isinstance(tile.block, CheckpointBlock):
                    numbers.add(tile.block.number)
        return cls(nb_cars, len(numbers))

    def update(self, index: int, block) -> None:
        """Met à jour le joueur index selon le bloc situé sous sa voiture."""
        p = self.progress[index]
        if p.finished or block is None:
            return
        if isinstance(block, CheckpointBlock):
            if block.number == p.next_checkpoint:
                p.next_checkpoint += 1
        elif isinstance(block, FinishLineBlock):
            if p.next_checkpoint == self.nb_checkpoints:
                p.laps += 1
                p.next_checkpoint = 0
                if p.laps >= self.total_laps:
                    p.finished = True
                    if self.winner is None:
                        self.winner = index