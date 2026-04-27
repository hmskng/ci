import random

class WumpusWorld:
    def __init__(self, size=4, pit_prob=0.2, wumpus_count=1):
        self.size = size
        self.pit_prob = pit_prob
        self.wumpus_count = wumpus_count
        self.agent_pos = (0, 0)
        self.arrow = True
        self.pits = set()
        self.wumpus_alive = set()
        
        # Initial Generation
        self.generate_pits()
        self.generate_wumpus()
        self.gold = self.random_empty_cell()

    def generate_pits(self):
        for i in range(self.size):
            for j in range(self.size):
                if (i, j) != (0, 0) and random.random() < self.pit_prob:
                    self.pits.add((i, j))

    def generate_wumpus(self):
        while len(self.wumpus_alive) < self.wumpus_count:
            cell = self.random_empty_cell()
            self.wumpus_alive.add(cell)

    def random_empty_cell(self):
        while True:
            cell = (random.randint(0, self.size - 1), random.randint(0, self.size - 1))
            if cell != (0, 0) and cell not in self.pits and cell not in self.wumpus_alive:
                return cell

    def neighbors(self, pos):
        x, y = pos
        moves = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
        return [(i, j) for i, j in moves if 0 <= i < self.size and 0 <= j < self.size]

    def get_sensors(self):
        sensors = {"stench": False, "breeze": False, "glitter": False}
        for n in self.neighbors(self.agent_pos):
            if n in self.wumpus_alive: sensors["stench"] = True
            if n in self.pits: sensors["breeze"] = True
        if self.agent_pos == self.gold: sensors["glitter"] = True
        return sensors

    def move(self, direction):
        x, y = self.agent_pos
        dx, dy = direction
        nx, ny = x + dx, y + dy
        if 0 <= nx < self.size and 0 <= ny < self.size:
            self.agent_pos = (nx, ny)
            return False # No bump
        return True # Bump

    def shoot(self, direction):
        if not self.arrow: return False
        self.arrow = False
        x, y = self.agent_pos
        dx, dy = direction
        # Bullet travels in a line
        while 0 <= x < self.size and 0 <= y < self.size:
            if (x, y) in self.wumpus_alive:
                self.wumpus_alive.remove((x, y))
                return True
            x += dx
            y += dy
        return False

    def getFromUser(self):
        print(f"\n--- World Setup (Size {self.size}x{self.size}) ---")
        print(f"Current random Pits: {self.pits}")
        u_input = input("Enter pits as 'r,c r,c' (e.g. 1,2 0,3) or Enter to keep: ")
        if u_input.strip():
            self.pits = {tuple(map(int, p.split(','))) for p in u_input.split()}
        
        u_gold = input(f"Enter Gold pos 'r,c' (Current {self.gold}): ")
        if u_gold.strip():
            self.gold = tuple(map(int, u_gold.split(',')))

class Agent:
    def __init__(self, world):
        self.world = world
        self.directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def run(self):
        print("\n--- Simulation Started ---")
        steps = 0
        while steps < 50:
            sensors = self.world.get_sensors()
            print(f"Step {steps} | Pos: {self.world.agent_pos} | Sensors: {sensors}")

            if sensors["glitter"]:
                print("✨ GOLD FOUND! Agent wins!")
                break

            # 80% chance to move, 20% chance to shoot if arrow exists
            action = "move" if not self.world.arrow or random.random() > 0.2 else "shoot"

            if action == "move":
                move_dir = random.choice(self.directions)
                if self.world.move(move_dir):
                    print("💥 Bump! Hit a wall.")
            else:
                shoot_dir = random.choice(self.directions)
                print(f"🏹 Arrow fired {shoot_dir}!")
                if self.world.shoot(shoot_dir):
                    print("😱 SCREAM! A Wumpus was killed.")

            # Check Hazards
            if self.world.agent_pos in self.world.pits:
                print("🕳️ Agent fell into a PIT. Game Over.")
                break
            if self.world.agent_pos in self.world.wumpus_alive:
                print("🦁 Agent was eaten by a WUMPUS. Game Over.")
                break
            steps += 1
        else:
            print("⏳ Agent timed out.")

# Initialization
world = WumpusWorld(size=4, pit_prob=0.1, wumpus_count=1)
world.getFromUser()
agent = Agent(world)
agent.run()

