#!/usr/bin/env python3
"""Plot training curves for Dino Run agents."""

import os
import sys

import matplotlib.pyplot as plt
import numpy as np


def rolling_average(data, window=50):
    if len(data) < window:
        return data
    cumsum = np.cumsum(data)
    cumsum[window:] = cumsum[window:] - cumsum[:-window]
    result = np.copy(data).astype(float)
    result[window - 1 :] = cumsum[window - 1 :] / window
    return result


def plot_tabular():
    path = "results/tabular_training.npz"
    if not os.path.exists(path):
        print(f"No tabular training data found at {path}")
        return False
    data = np.load(path)
    scores = data["scores"]
    avg = rolling_average(scores)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(scores, alpha=0.3, color="steelblue", label="Score")
    ax.plot(avg, color="steelblue", linewidth=2, label="Rolling avg (50)")
    ax.set_xlabel("Episode")
    ax.set_ylabel("Score")
    ax.set_title("Tabular Q-Learning Training")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    os.makedirs("results", exist_ok=True)
    fig.savefig("results/tabular_training.png", dpi=150)
    print("Saved results/tabular_training.png")
    return True


def plot_dqn():
    path = "results/dqn_training.npz"
    if not os.path.exists(path):
        print(f"No DQN training data found at {path}")
        return False
    data = np.load(path)
    scores = data["scores"]
    losses = data["losses"]
    avg_scores = rolling_average(scores)
    avg_losses = rolling_average(losses)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

    ax1.plot(scores, alpha=0.3, color="darkorange", label="Score")
    ax1.plot(avg_scores, color="darkorange", linewidth=2, label="Rolling avg (50)")
    ax1.set_xlabel("Episode")
    ax1.set_ylabel("Score")
    ax1.set_title("DQN Training — Score")
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    ax2.plot(losses, alpha=0.3, color="crimson", label="Loss")
    ax2.plot(avg_losses, color="crimson", linewidth=2, label="Rolling avg (50)")
    ax2.set_xlabel("Episode")
    ax2.set_ylabel("Loss")
    ax2.set_title("DQN Training — Loss")
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    fig.tight_layout()
    os.makedirs("results", exist_ok=True)
    fig.savefig("results/dqn_training.png", dpi=150)
    print("Saved results/dqn_training.png")
    return True


def main():
    found = False
    found |= plot_tabular()
    found |= plot_dqn()
    if found:
        plt.show()
    else:
        print("No training data found. Run train.py first.")


if __name__ == "__main__":
    main()
