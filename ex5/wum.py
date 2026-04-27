import random

class WumpusWorld:
    def __init__(self, size=4, pit_prob=0.2, wumpus_count=1):
        self.size = size
        self.pit_prob = pit_prob
        self.wumpus_count = wumpus_count
        self.agent_pos = (0, 0)
        self.arrow = True

        self.pits = set()
        self.wumpus = set()
        self.wumpus_alive = set()

        self.generate_pits()
        self.generate_wumpus()
        self.gold = self.random_empty_cell()

    def generate_pits(self):
        for i in range(self.size):
            for j in range(self.size):
                if (i, j) != (0, 0) and random.random() < self.pit_prob:
                    self.pits.add((i, j))

    def generate_wumpus(self):
        while len(self.wumpus) < self.wumpus_count:
            cell = self.random_empty_cell()
            self.wumpus.add(cell)
            self.wumpus_alive.add(cell)

    def random_empty_cell(self):
        while True:
            cell = (random.randint(0, self.size - 1),
                    random.randint(0, self.size - 1))
            if cell != (0, 0) and cell not in self.pits and cell not in self.wumpus:
                return cell

    def neighbors(self, pos):
        x, y = pos
        moves = [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
        return [(i,j) for i,j in moves if 0 <= i < self.size and 0 <= j < self.size]

    def get_sensors(self):
        sensors = {
            "stench": False,
            "breeze": False,
            "glitter": False
        }

        for n in self.neighbors(self.agent_pos):
            if n in self.wumpus_alive:
                sensors["stench"] = True
            if n in self.pits:
                sensors["breeze"] = True

        if self.agent_pos == self.gold:
            sensors["glitter"] = True

        return sensors

    def move(self, direction):
        x, y = self.agent_pos
        dx, dy = direction
        nx, ny = x + dx, y + dy

        if 0 <= nx < self.size and 0 <= ny < self.size:
            self.agent_pos = (nx, ny)
            return False  # no bump
        return True  # bump

    def shoot(self, direction):
        if not self.arrow:
            return False

        self.arrow = False
        x, y = self.agent_pos
        dx, dy = direction

        while 0 <= x < self.size and 0 <= y < self.size:
            if (x, y) in self.wumpus_alive:
                self.wumpus_alive.remove((x, y))
                return True
            x += dx
            y += dy
        return False
    def getFromUser(self):
        print(self.pits)
        self.pits=set(input("Enter the pits location"))

class Agent:
    def __init__(self, world):
        self.world = world
        self.moves = [(1,0),(-1,0),(0,1),(0,-1)]

    def run(self):
        while True:
            sensors = self.world.get_sensors()
            print("\nPosition:", self.world.agent_pos)
            print("Sensors:", sensors)

            if sensors["glitter"]:
                print("Gold found! Agent wins!")
                break

            action = random.choice(["move", "shoot"])

            if action == "move":
                bump = self.world.move(random.choice(self.moves))
                if bump:
                    print("Bump detected")

            else:
                scream = self.world.shoot(random.choice(self.moves))
                if scream:
                    print("Scream! Wumpus killed")
            if self.world.agent_pos in self.world.pits:
                print("Agent fell into pit!")
                break

            if self.world.agent_pos in self.world.wumpus_alive:
                print("Agent eaten by Wumpus!")
                break
world = WumpusWorld(size=6, pit_prob=0.15, wumpus_count=2)
world.getFromUser()
agent = Agent(world)
agent.run()
