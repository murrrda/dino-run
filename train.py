#!/usr/bin/env python3
"""Training entry point for tabular Q-learning and DQN agents."""

import argparse
import os
import time

import numpy as np

import config
from game.environment import DinoGameEnv


def train_tabular(episodes, resume):
    from agent.q_table_agent import QTableAgent

    agent = QTableAgent()
    if resume and os.path.exists("checkpoints/q_table.npz"):
        agent.load("checkpoints/q_table.npz")
        print(f"Resumed tabular agent (epsilon={agent.epsilon:.4f})")

    env = DinoGameEnv()
    scores = []
    best_score = 0

    for ep in range(1, episodes + 1):
        state = env.reset()
        total_reward = 0

        while not env.done:
            action = agent.select_action(state)
            next_state, reward, done, info = env.step(action)
            agent.update(state, action, reward, next_state, done)
            state = next_state
            total_reward += reward

        agent.decay_epsilon()
        score = info["score"]
        scores.append(score)

        if score > best_score:
            best_score = score
            agent.save("checkpoints/q_table_best.npz")

        if ep % 50 == 0:
            avg = np.mean(scores[-50:])
            print(
                f"Episode {ep:5d} | Score: {score:6d} | "
                f"Avg50: {avg:8.1f} | Best: {best_score:6d} | "
                f"Eps: {agent.epsilon:.4f}"
            )

        if ep % config.CHECKPOINT_INTERVAL == 0:
            agent.save("checkpoints/q_table.npz")

    agent.save("checkpoints/q_table.npz")
    os.makedirs("results", exist_ok=True)
    np.savez("results/tabular_training.npz", scores=np.array(scores))
    print(f"\nTraining complete. Best score: {best_score}")
    return scores


def train_dqn(episodes, resume):
    from agent.dqn_agent import DQNAgent

    agent = DQNAgent()
    if resume and os.path.exists("checkpoints/dqn.pt"):
        agent.load("checkpoints/dqn.pt")
        print(f"Resumed DQN agent (epsilon={agent.epsilon:.4f})")

    env = DinoGameEnv()
    scores = []
    losses = []
    best_score = 0

    for ep in range(1, episodes + 1):
        state = env.reset()
        ep_loss = []

        while not env.done:
            action = agent.select_action(state)
            next_state, reward, done, info = env.step(action)
            agent.store_transition(state, action, reward, next_state, done)
            loss = agent.train_step()
            if loss > 0:
                ep_loss.append(loss)
            state = next_state

        agent.decay_epsilon()
        score = info["score"]
        scores.append(score)
        avg_loss = np.mean(ep_loss) if ep_loss else 0.0
        losses.append(avg_loss)

        if score > best_score:
            best_score = score
            agent.save("checkpoints/dqn_best.pt")

        if ep % 50 == 0:
            avg = np.mean(scores[-50:])
            print(
                f"Episode {ep:5d} | Score: {score:6d} | "
                f"Avg50: {avg:8.1f} | Best: {best_score:6d} | "
                f"Eps: {agent.epsilon:.4f} | Loss: {avg_loss:.4f}"
            )

        if ep % config.CHECKPOINT_INTERVAL == 0:
            agent.save("checkpoints/dqn.pt")

    agent.save("checkpoints/dqn.pt")
    os.makedirs("results", exist_ok=True)
    np.savez(
        "results/dqn_training.npz",
        scores=np.array(scores),
        losses=np.array(losses),
    )
    print(f"\nTraining complete. Best score: {best_score}")
    return scores


def main():
    parser = argparse.ArgumentParser(description="Train Dino Run RL agents")
    parser.add_argument(
        "--agent",
        choices=["tabular", "dqn"],
        default="tabular",
        help="Agent type to train",
    )
    parser.add_argument(
        "--episodes", type=int, default=3000, help="Number of training episodes"
    )
    parser.add_argument(
        "--resume", action="store_true", help="Resume from checkpoint"
    )
    args = parser.parse_args()

    print(f"Training {args.agent} agent for {args.episodes} episodes...")
    start = time.time()

    if args.agent == "tabular":
        train_tabular(args.episodes, args.resume)
    else:
        train_dqn(args.episodes, args.resume)

    elapsed = time.time() - start
    print(f"Total time: {elapsed:.1f}s")


if __name__ == "__main__":
    main()
