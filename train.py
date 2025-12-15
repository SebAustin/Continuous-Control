#!/usr/bin/env python
"""
Standalone training script for DDPG agent in Unity Reacher environment.
This script trains the agent and saves checkpoint files when the environment is solved.
"""

from unityagents import UnityEnvironment
import numpy as np
from collections import deque
import torch
import matplotlib.pyplot as plt

from ddpg_agent import Agent


def ddpg(env, brain_name, agent, num_agents, n_episodes=500, max_t=1000, print_every=10):
    """Deep Deterministic Policy Gradients (DDPG).
    
    Params
    ======
        env: Unity environment instance
        brain_name: name of the brain in the environment
        agent: DDPG agent instance
        num_agents: number of parallel agents
        n_episodes (int): maximum number of training episodes
        max_t (int): maximum number of timesteps per episode
        print_every (int): print average score every N episodes
    """
    scores_deque = deque(maxlen=100)
    scores = []
    average_scores = []
    max_score = -np.Inf
    
    for i_episode in range(1, n_episodes+1):
        env_info = env.reset(train_mode=True)[brain_name]
        states = env_info.vector_observations
        agent.reset()
        score = np.zeros(num_agents)
        
        for t in range(max_t):
            actions = agent.act(states)
            env_info = env.step(actions)[brain_name]
            next_states = env_info.vector_observations
            rewards = env_info.rewards
            dones = env_info.local_done
            agent.step(states, actions, rewards, next_states, dones)
            states = next_states
            score += rewards
            if np.any(dones):
                break 
        
        scores_deque.append(np.mean(score))
        scores.append(np.mean(score))
        average_scores.append(np.mean(scores_deque))
        
        print('\rEpisode {}\tAverage Score: {:.2f}\tScore: {:.2f}'.format(
            i_episode, np.mean(scores_deque), np.mean(score)), end="")
        
        if i_episode % print_every == 0:
            print('\rEpisode {}\tAverage Score: {:.2f}'.format(i_episode, np.mean(scores_deque)))
        
        if np.mean(scores_deque) >= 30.0:
            print('\nEnvironment solved in {:d} episodes!\tAverage Score: {:.2f}'.format(
                i_episode-100, np.mean(scores_deque)))
            torch.save(agent.actor_local.state_dict(), 'checkpoint_actor.pth')
            torch.save(agent.critic_local.state_dict(), 'checkpoint_critic.pth')
            break
    
    return scores, average_scores


def main():
    """Main training function."""
    print("Starting DDPG training for Unity Reacher environment...")
    print("=" * 60)
    
    # Initialize environment
    print("\n1. Initializing Unity environment...")
    env = UnityEnvironment(file_name='Reacher.app')
    
    # Get the default brain
    brain_name = env.brain_names[0]
    brain = env.brains[brain_name]
    
    # Reset the environment
    env_info = env.reset(train_mode=True)[brain_name]
    
    # Get environment parameters
    num_agents = len(env_info.agents)
    print(f'   Number of agents: {num_agents}')
    
    action_size = brain.vector_action_space_size
    print(f'   Action size: {action_size}')
    
    states = env_info.vector_observations
    state_size = states.shape[1]
    print(f'   State size: {state_size}')
    
    # Create agent
    print("\n2. Creating DDPG agent...")
    agent = Agent(state_size=state_size, action_size=action_size, random_seed=2, num_agents=num_agents)
    print("   Agent created successfully!")
    
    # Train the agent
    print("\n3. Starting training...")
    print("   Training will stop when average score >= 30.0 over 100 episodes")
    print("   or after 500 episodes, whichever comes first.")
    print("=" * 60)
    scores, average_scores = ddpg(env, brain_name, agent, num_agents, n_episodes=500)
    
    print("\n" + "=" * 60)
    print("4. Training complete!")
    print(f"   Final episode: {len(scores)}")
    print(f"   Final average score: {average_scores[-1]:.2f}")
    
    # Plot results
    print("\n5. Generating training plot...")
    fig = plt.figure(figsize=(10, 6))
    ax = fig.add_subplot(111)
    plt.plot(np.arange(1, len(scores)+1), scores, label='Score', alpha=0.6)
    plt.plot(np.arange(1, len(average_scores)+1), average_scores, label='Average Score (100 episodes)', linewidth=2)
    plt.ylabel('Score')
    plt.xlabel('Episode #')
    plt.title('DDPG Training Progress')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('training_plot.png', dpi=150, bbox_inches='tight')
    print("   Training plot saved as 'training_plot.png'")
    
    # Close environment
    print("\n6. Closing environment...")
    env.close()
    print("   Environment closed.")
    
    print("\n" + "=" * 60)
    print("Training session complete!")
    print("Checkpoint files saved:")
    print("  - checkpoint_actor.pth")
    print("  - checkpoint_critic.pth")
    print("=" * 60)


if __name__ == "__main__":
    main()

