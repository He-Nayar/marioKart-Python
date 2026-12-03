from constants import GameState, GRID_ROWS, GRID_COLS,  CAR_COLOR_P1, CAR_COLOR_P2
from model.car import Car
from model.circuit import Circuit
from model.race import Race #lizaaaaa a rajouteb cette classe Race que j ai cree
from model.karts import KARTS

#from model.road_tile import RoadTile
#from model.terrain import Road, Grass, Dirt, Ice, Void
#from model.block import CheckpointBlock, StartBlock, FinishLineBlock, BoostBlock

class GameModel:

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.cars: list[Car] = []  #cars[0] = joueur 1, cars[1] = joueur 2
#liza a rajoute
        self.race: Race | None = None
        self.track_objects: list = []   # bananes et bombes posées sur la piste
        self.selected_circuit: int = 0  # circuit choisi dans le menu
        self.selected_karts: list[int] = [1, 1]   # kart choisi par chaque joueur 

    def load_circuit(self, path:str="circuits/circuit1.txt") -> None:
        
       # grid = [[RoadTile(col=col_idx, row=row_idx,
                         #  terrain=self._test_terrain(col_idx, row_idx),
                          # block= self._test_block(col_idx, row_idx))
               # for col_idx in range(GRID_COLS)] for row_idx in range(GRID_ROWS)]
       # self.circuit = Circuit(grid=grid)
        """ charger le circuit depuis un fichier texte """
              
        self.circuit = Circuit.from_file(path)
               
        self.spawn_cars()
        self.race = Race.from_circuit(self.circuit, len(self.cars))
        self.track_objects = []

   # def _test_block(self, col: int, row: int):
       # """Blocs de test,fichiers en attendant les  de circuit."""
       # if (col, row) == (2, 1):
           # return StartBlock(1)
       # if (col, row) == (2, 2):
        #    return StartBlock(2)
        #if col == 5 and 1 <= row <= 3:
         #   return BoostBlock()
        #if (col, row) == (8, 9):
         #   return CheckpointBlock(0)
        #if col == 13 and 1 <= row <= 3:
         #   return FinishLineBlock()
        #return None

    #def _test_terrain(self, col:int, row: int):
     #   """terrain de test en attaensant les fichier text"""
      #  if row==0 or row==GRID_ROWS -1 or col==0 or col== GRID_COLS-1:
       #     return Void()
        #if row <= 3 :
         #   return Road()
        #if row <= 5 :
         #   return Grass()
        #if row <=7:
         #   return Dirt()
        #return Ice()

    def spawn_cars(self) -> None:
        """Cree les deux voitures cote a cote sur la grille"""
        """  place les deux voitures sur les blocs de depart 1&2 """
        col1, row1= self.circuit.find_start(1)
        col2, row2= self.circuit.find_start(2)
        kart_p1 = KARTS[self.selected_karts[0]]   # classe du kart choisi par le joueur 1
        kart_p2 = KARTS[self.selected_karts[1]]   # classe du kart choisi par le joueur 2
        self.cars = [kart_p1(col1, row1, CAR_COLOR_P1), kart_p2(col2, row2, CAR_COLOR_P2)]
    def use_item(self, index: int) -> None:
        """Fait utiliser son objet au joueur index (0 = joueur 1, 1 = joueur 2)."""
        car = self.cars[index]
        if car.item is not None:
            item = car.item
            car.item = None
            item.use(car, self)    

    #def update(self) -> None:
    #     if self.state != GameState.RACING or self.circuit is None:
    #         return
        
    #     for car in self.cars:
    #         col, row= car.get_tile_position()
    #         tile = self.circuit.get_tile(col,row)
    #         if tile is None:
    #             car.respawn()
    #         else:
    #             """on demande à ce terrain d'agir sur la voiture peut importe le terrain"""
    #             """ le terrain puis le block agissent sur la voiture"""
    #             tile.terrain.apply_to(car) 
    #             if tile.block is not None :
    #                 tile.block.on_enter(car)
    #         car.update_position()

    def update(self) -> None:
        """Met à jour les voitures, la course et les objets posés, pour une image."""
        if self.state != GameState.RACING or self.circuit is None:
            return
        self.race.tick()
        for i, car in enumerate(self.cars):
            col, row = car.get_tile_position()
            tile = self.circuit.get_tile(col, row)
            if tile is None:
                car.respawn()
            else:
                tile.terrain.apply_to(car)
                if tile.block is not None:
                    tile.block.on_enter(car)
                    self.race.update(i, tile.block)
            car.update_position()

        for obj in self.track_objects:
            obj.update(self)
        self.track_objects = [obj for obj in self.track_objects if obj.active]

        if self.race.winner is not None:
            self.state = GameState.FINISHED