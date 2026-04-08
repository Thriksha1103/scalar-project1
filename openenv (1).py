import random

class OpenEnv:
    def __init__(self, size=5):
        self.size = size
        self.reset()

    def reset(self):
        self.agent = [0, 0]
        self.goal = [self.size - 1, self.size - 1]
        self.steps = 0
        return self.state()

    def state(self):
        return {
            "agent": self.agent,
            "goal": self.goal,
            "steps": self.steps
        }

    def step(self, action):
        # Actions: 0=up, 1=down, 2=left, 3=right
        move = {
            0: (-1, 0),
            1: (1, 0),
            2: (0, -1),
            3: (0, 1)
        }

        dx, dy = move[action]
        new_x = self.agent[0] + dx
        new_y = self.agent[1] + dy

        # Stay inside grid
        if 0 <= new_x < self.size and 0 <= new_y < self.size:
            self.agent = [new_x, new_y]

        self.steps += 1

        # Reward system
        reward = -1
        done = False

        if self.agent == self.goal:
            reward = 10
            done = True

        return self.state(), reward, done


# 🚀 Run the environment
env = OpenEnv()

state = env.reset()
print("Start:", state)

done = False

while not done:
    action = random.randint(0, 3)  # random move
    state, reward, done = env.step(action)

    print("State:", state, "Reward:", reward)

print("🎉 Goal Reached!")