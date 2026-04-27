import random

class WumpusWorld:
    def __init__(self, size=4):
        self.size = size
        self.grid = [['' for _ in range(size)] for _ in range(size)]
        self.agent_pos = [0, 0]
        self.gold_pos = [random.randint(0, 3), random.randint(0, 3)]
        self.wumpus_pos = [random.randint(0, 3), random.randint(0, 3)]
        self.pits = [[random.randint(0, 3), random.randint(0, 3)] for _ in range(3)]
        # Ensure start (0,0) is safe
        self.grid[0][0] = 'Safe'
        
    def get_percepts(self):
        x, y = self.agent_pos
        percepts = {'breeze': False, 'stench': False, 'glitter': False}
        
        if self.agent_pos == self.gold_pos:
            percepts['glitter'] = True
            
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < self.size and 0 <= ny < self.size:
                if [nx, ny] == self.wumpus_pos: percepts['stench'] = True
                if [nx, ny] in self.pits: percepts['breeze'] = True
        return percepts

class WumpusAgent:
    def __init__(self, world):
        self.world = world
        self.kb = [[{'safe': 'unknown', 'visited': False} for _ in range(world.size)] for _ in range(world.size)]
        self.kb[0][0] = {'safe': True, 'visited': True}
        self.safe_to_visit = []

    def update_knowledge(self, percepts):
        x, y = self.world.agent_pos
        self.kb[x][y]['visited'] = True
        
        # Logic: If no breeze/stench, all neighbors are safe
        if not percepts['breeze'] and not percepts['stench']:
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.world.size and 0 <= ny < self.world.size:
                    self.kb[nx][ny]['safe'] = True
                    if not self.kb[nx][ny]['visited'] and [nx, ny] not in self.safe_to_visit:
                        self.safe_to_visit.append([nx, ny])

    def move(self):
        if self.safe_to_visit:
            self.world.agent_pos = self.safe_to_visit.pop(0)
            print(f"Moving to safe cell: {self.world.agent_pos}")
        else:
            print("No more guaranteed safe moves!")

# Run Simulation
game = WumpusWorld()
agent = WumpusAgent(game)

for step in range(5):
    p = game.get_percepts()
    print(f"Step {step} | Pos: {game.agent_pos} | Percepts: {p}")
    if p['glitter']: 
        print("Gold found! Victory!")
        break
    agent.update_knowledge(p)
    agent.move()

