"""Tabular Q-learning agent with state discretization."""

import os

import numpy as np

import config


# Discretization bins for each state feature
BINS = [
    np.array([0.6, 0.7, 0.85]),           # dino_y: 4 bins (high, mid, low, ground)
    np.array([-0.3, 0.0, 0.3]),            # dino_vel_y: 4 bins
    np.array([0.5]),                        # is_jumping: 2 bins
    np.array([0.5]),                        # is_ducking: 2 bins
    np.array([0.05, 0.1, 0.2, 0.35, 0.6]),  # obstacle_dx: 6 bins
    np.array([0.5, 0.8]),                   # obstacle_y: 3 bins
    np.array([0.4, 0.7]),                   # obstacle_width: 3 bins
    np.array([0.4, 0.7]),                   # game_speed: 3 bins
]

# Number of discrete values per feature
BIN_COUNTS = [len(b) + 1 for b in BINS]  # [4, 4, 2, 2, 6, 3, 3, 3]


def discretize(state):
    """Convert continuous state vector to a tuple of bin indices."""
    indices = []
    for i, val in enumerate(state):
        indices.append(int(np.digitize(val, BINS[i])))
    return tuple(indices)


def state_to_index(discrete_state):
    """Flatten discrete state tuple to a single integer index."""
    idx = 0
    multiplier = 1
    for i in reversed(range(len(discrete_state))):
        idx += discrete_state[i] * multiplier
        multiplier *= BIN_COUNTS[i]
    return idx


TOTAL_STATES = 1
for c in BIN_COUNTS:
    TOTAL_STATES *= c


class QTableAgent:
    """Tabular Q-learning with epsilon-greedy exploration."""

    def __init__(self):
        self.q_table = np.zeros((TOTAL_STATES, config.NUM_ACTIONS), dtype=np.float32)
        self.alpha = config.Q_ALPHA
        self.gamma = config.Q_GAMMA
        self.epsilon = config.Q_EPSILON_START
        self.epsilon_end = config.Q_EPSILON_END
        self.epsilon_decay = config.Q_EPSILON_DECAY
        self.training = True

    def select_action(self, state):
        """Epsilon-greedy action selection."""
        ds = discretize(state)
        si = state_to_index(ds)
        if self.training and np.random.random() < self.epsilon:
            return np.random.randint(config.NUM_ACTIONS)
        return int(np.argmax(self.q_table[si]))

    def update(self, state, action, reward, next_state, done):
        """Bellman TD(0) update."""
        si = state_to_index(discretize(state))
        si_next = state_to_index(discretize(next_state))
        target = reward
        if not done:
            target += self.gamma * np.max(self.q_table[si_next])
        self.q_table[si, action] += self.alpha * (target - self.q_table[si, action])

    def decay_epsilon(self):
        self.epsilon = max(self.epsilon_end, self.epsilon * self.epsilon_decay)

    def save(self, path="checkpoints/q_table.npz"):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        np.savez(path, q_table=self.q_table, epsilon=self.epsilon)

    def load(self, path="checkpoints/q_table.npz"):
        data = np.load(path)
        self.q_table = data["q_table"]
        self.epsilon = float(data["epsilon"])
