"""DQN neural network model (PyTorch)."""

import torch
import torch.nn as nn

import config


class DQN(nn.Module):
    """Simple feedforward network: state -> Q-values for each action."""

    def __init__(
        self,
        state_dim=config.STATE_DIM,
        num_actions=config.NUM_ACTIONS,
        hidden_size=config.DQN_HIDDEN_SIZE,
    ):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(state_dim, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, num_actions),
        )

    def forward(self, x):
        return self.net(x)
