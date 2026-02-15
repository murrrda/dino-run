"""DQN agent with target network and experience replay."""

import os

import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim

import config
from agent.model import DQN
from agent.replay_buffer import ReplayBuffer


class DQNAgent:
    """Deep Q-Network agent."""

    def __init__(self, device=None):
        if device is None:
            self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        else:
            self.device = torch.device(device)

        self.policy_net = DQN().to(self.device)
        self.target_net = DQN().to(self.device)
        self.target_net.load_state_dict(self.policy_net.state_dict())
        self.target_net.eval()

        self.optimizer = optim.Adam(self.policy_net.parameters(), lr=config.DQN_LR)
        self.buffer = ReplayBuffer(config.DQN_BUFFER_SIZE)

        self.epsilon = config.DQN_EPSILON_START
        self.epsilon_end = config.DQN_EPSILON_END
        self.epsilon_decay = config.DQN_EPSILON_DECAY
        self.gamma = config.DQN_GAMMA
        self.batch_size = config.DQN_BATCH_SIZE
        self.target_update = config.DQN_TARGET_UPDATE
        self.grad_clip = config.DQN_GRAD_CLIP

        self.step_count = 0
        self.training = True
        self.last_loss = 0.0

    def select_action(self, state):
        if self.training and np.random.random() < self.epsilon:
            return np.random.randint(config.NUM_ACTIONS)
        with torch.no_grad():
            t = torch.tensor(state, dtype=torch.float32, device=self.device).unsqueeze(0)
            q_values = self.policy_net(t)
            return int(q_values.argmax(dim=1).item())

    def store_transition(self, state, action, reward, next_state, done):
        self.buffer.push(state, action, reward, next_state, done)

    def train_step(self):
        """Sample a mini-batch and perform one gradient step. Returns loss."""
        if len(self.buffer) < self.batch_size:
            return 0.0

        states, actions, rewards, next_states, dones = self.buffer.sample(
            self.batch_size
        )

        states_t = torch.tensor(states, device=self.device)
        actions_t = torch.tensor(actions, device=self.device).unsqueeze(1)
        rewards_t = torch.tensor(rewards, device=self.device)
        next_states_t = torch.tensor(next_states, device=self.device)
        dones_t = torch.tensor(dones, device=self.device)

        # Q(s, a) from policy net
        q_values = self.policy_net(states_t).gather(1, actions_t).squeeze(1)

        # Target: r + gamma * max_a' Q_target(s', a')
        with torch.no_grad():
            next_q = self.target_net(next_states_t).max(dim=1)[0]
            target = rewards_t + self.gamma * next_q * (1.0 - dones_t)

        loss = nn.MSELoss()(q_values, target)

        self.optimizer.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(self.policy_net.parameters(), self.grad_clip)
        self.optimizer.step()

        # Update target network
        self.step_count += 1
        if self.step_count % self.target_update == 0:
            self.target_net.load_state_dict(self.policy_net.state_dict())

        self.last_loss = loss.item()
        return self.last_loss

    def decay_epsilon(self):
        self.epsilon = max(self.epsilon_end, self.epsilon * self.epsilon_decay)

    def save(self, path="checkpoints/dqn.pt"):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        torch.save(
            {
                "policy_net": self.policy_net.state_dict(),
                "target_net": self.target_net.state_dict(),
                "optimizer": self.optimizer.state_dict(),
                "epsilon": self.epsilon,
                "step_count": self.step_count,
            },
            path,
        )

    def load(self, path="checkpoints/dqn.pt"):
        checkpoint = torch.load(path, map_location=self.device, weights_only=True)
        self.policy_net.load_state_dict(checkpoint["policy_net"])
        self.target_net.load_state_dict(checkpoint["target_net"])
        self.optimizer.load_state_dict(checkpoint["optimizer"])
        self.epsilon = checkpoint["epsilon"]
        self.step_count = checkpoint["step_count"]
