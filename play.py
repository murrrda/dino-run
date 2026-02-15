#!/usr/bin/env python3
"""Watch a trained agent play or play manually."""

import argparse
import sys

import pygame

import config
from game.environment import DinoGameEnv
from game.renderer import GameRenderer


def play_human(speed):
    env = DinoGameEnv()
    renderer = GameRenderer()
    state = env.reset()

    running = True
    while running:
        # Handle input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if env.done:
                    state = env.reset()

        keys = pygame.key.get_pressed()
        if not env.done:
            if keys[pygame.K_SPACE] or keys[pygame.K_UP]:
                action = 1  # jump
            elif keys[pygame.K_DOWN]:
                action = 2  # duck
            else:
                action = 0  # run
            state, reward, done, info = env.step(action)

        info_text = "HUMAN"
        if env.done:
            info_text += f"  |  GAME OVER - Score: {env.score}  |  SPACE to restart"
        renderer.draw(env, info_text)

        renderer.clock.tick(int(config.FPS * speed))

    renderer.close()


def play_agent(agent_type, speed):
    env = DinoGameEnv()
    renderer = GameRenderer()

    if agent_type == "tabular":
        from agent.q_table_agent import QTableAgent

        agent = QTableAgent()
        try:
            agent.load("checkpoints/q_table_best.npz")
        except FileNotFoundError:
            agent.load("checkpoints/q_table.npz")
        agent.training = False
    else:
        from agent.dqn_agent import DQNAgent

        agent = DQNAgent()
        try:
            agent.load("checkpoints/dqn_best.pt")
        except FileNotFoundError:
            agent.load("checkpoints/dqn.pt")
        agent.training = False

    state = env.reset()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and env.done:
                    state = env.reset()
                if event.key == pygame.K_ESCAPE:
                    running = False

        if not env.done:
            action = agent.select_action(state)
            state, reward, done, info = env.step(action)

        action_names = ["RUN", "JUMP", "DUCK"]
        info_text = f"{agent_type.upper()}"
        if not env.done:
            info_text += f"  |  Action: {action_names[action]}"
        else:
            info_text += f"  |  GAME OVER - Score: {env.score}  |  SPACE to restart"
        renderer.draw(env, info_text)

        renderer.clock.tick(int(config.FPS * speed))

    renderer.close()


def main():
    parser = argparse.ArgumentParser(description="Play Dino Run")
    parser.add_argument(
        "--human", action="store_true", help="Play manually"
    )
    parser.add_argument(
        "--agent",
        choices=["tabular", "dqn"],
        default="tabular",
        help="Agent type to watch",
    )
    parser.add_argument(
        "--speed", type=float, default=1.0, help="Game speed multiplier"
    )
    args = parser.parse_args()

    if args.human:
        play_human(args.speed)
    else:
        play_agent(args.agent, args.speed)


if __name__ == "__main__":
    main()
