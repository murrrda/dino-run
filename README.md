# Dino Run — Reinforcement Learning Agent

A Chrome Dino Run game clone built with Python and Pygame, featuring two RL agents that learn to play:

1. **Tabular Q-learning** — classic TD method with a discretized Q-table and Bellman updates
2. **DQN** — Deep Q-Network using PyTorch, with experience replay and a target network

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Generate the pixel art sprites (only needed once):

```bash
python generate_sprites.py
```

## Usage

### Play manually

```bash
python play.py --human
```

Controls: **Space/Up** to jump, **Down** to duck.

### Train an agent

```bash
python train.py --agent tabular --episodes 3000
python train.py --agent dqn --episodes 2000
```

Use `--resume` to continue training from a checkpoint.

### Watch a trained agent play

```bash
python play.py --agent tabular
python play.py --agent dqn
python play.py --agent tabular --speed 0.5  # slow-motion
```

### Plot training curves

```bash
python plot_results.py
```

Generates PNG charts in `results/`.

## Project Structure

```
config.py                  # Game constants and RL hyperparameters
assets/                    # Pixel art sprites (generated)
game/
  sprites.py               # Dino and Obstacle classes (pure Python)
  environment.py           # Headless RL environment (Gym-like interface)
  renderer.py              # Pygame rendering
agent/
  q_table_agent.py         # Tabular Q-learning with state discretization
  model.py                 # DQN neural network (PyTorch)
  replay_buffer.py         # Experience replay buffer
  dqn_agent.py             # DQN agent with target network
train.py                   # Training entry point
play.py                    # Human play / agent visualization
plot_results.py            # Training curve plots
generate_sprites.py        # Sprite image generator
```

## How It Works

The game environment provides an 8-dimensional state vector (dino position, velocity, nearest obstacle distance/height, game speed) and 3 actions (run, jump, duck). Obstacles are cacti (80%) and birds (20%) at varying heights.

**Q-learning** discretizes the state into ~10k bins and maintains a table of Q-values updated via the Bellman equation:

```
Q[s, a] += alpha * (reward + gamma * max(Q[s']) - Q[s, a])
```

**DQN** replaces the table with a neural network (8 -> 128 -> 128 -> 3) trained to minimize the same Bellman error, using experience replay and a periodically-synced target network for stability.

## License

See [LICENSE](LICENSE).
