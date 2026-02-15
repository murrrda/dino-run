# ── Game Constants ──────────────────────────────────────────────
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 300
FPS = 60
GROUND_Y = 230  # y position of the ground line

# Dino
DINO_START_X = 50
DINO_WIDTH = 44
DINO_HEIGHT = 48
DINO_DUCK_WIDTH = 58
DINO_DUCK_HEIGHT = 30
JUMP_VELOCITY = -12.0
GRAVITY = 0.6

# Obstacles
CACTUS_SMALL_W, CACTUS_SMALL_H = 18, 36
CACTUS_LARGE_W, CACTUS_LARGE_H = 26, 50
CACTUS_GROUP_W, CACTUS_GROUP_H = 50, 36
BIRD_W, BIRD_H = 42, 30
BIRD_HEIGHTS = [GROUND_Y - 70, GROUND_Y - 30]  # high (duck), low (jump)
OBSTACLE_GAP_MIN = 200
OBSTACLE_GAP_MAX = 400

# Speed
INITIAL_SPEED = 6.0
MAX_SPEED = 16.0
SPEED_INCREMENT = 0.002  # per frame

# Collision margin (pixels of forgiveness)
COLLISION_MARGIN = 6

# ── RL Hyperparameters ─────────────────────────────────────────
# Tabular Q-learning
Q_ALPHA = 0.1
Q_GAMMA = 0.99
Q_EPSILON_START = 1.0
Q_EPSILON_END = 0.01
Q_EPSILON_DECAY = 0.999

# DQN
DQN_LR = 1e-4
DQN_GAMMA = 0.99
DQN_BATCH_SIZE = 64
DQN_BUFFER_SIZE = 100_000
DQN_TARGET_UPDATE = 1000  # steps between target network sync
DQN_EPSILON_START = 1.0
DQN_EPSILON_END = 0.01
DQN_EPSILON_DECAY = 0.999
DQN_HIDDEN_SIZE = 128
DQN_GRAD_CLIP = 1.0

# Rewards
REWARD_ALIVE = 1.0
REWARD_DEATH = -100.0

# Training
CHECKPOINT_INTERVAL = 100  # episodes
STATE_DIM = 8
NUM_ACTIONS = 3  # 0=run, 1=jump, 2=duck
