#!/usr/bin/env python
"""
Create test checkpoint files for Crawler with initialized (but untrained) weights.
This allows testing the checkpoint loading mechanism in the notebook
while full training runs separately.

Note: These are NOT trained weights - the agent will perform randomly.
They are only for testing the loading mechanism.
"""

import torch
from model import Actor, Critic

# Crawler environment parameters (need to match the actual environment)
# We'll use larger networks since Crawler has more complex state/action spaces
state_size = 129  # Crawler has 129 state variables
action_size = 20  # Crawler has 20 continuous actions
seed = 10

print("=" * 60)
print("Creating Crawler Test Checkpoint Files")
print("=" * 60)
print()
print("⚠️  WARNING: These are TEST checkpoints with random weights!")
print("   The agent will NOT perform well with these weights.")
print("   They are only for testing the checkpoint loading mechanism.")
print()

# Create initialized networks
print("1. Creating Actor network...")
print(f"   State size: {state_size}")
print(f"   Action size: {action_size}")
actor = Actor(state_size, action_size, seed)
print("   ✅ Actor created")

print("2. Creating Critic network...")
critic = Critic(state_size, action_size, seed)
print("   ✅ Critic created")

# Save the initialized weights
print("3. Saving checkpoint files...")
torch.save(actor.state_dict(), 'crawler_actor.pth')
torch.save(critic.state_dict(), 'crawler_critic.pth')
print("   ✅ Saved crawler_actor.pth")
print("   ✅ Saved crawler_critic.pth")

print()
print("=" * 60)
print("Crawler test checkpoints created successfully!")
print("=" * 60)
print()
print("You can now test the loading mechanism in your notebook:")
print("```python")
print("agent.actor_local.load_state_dict(torch.load('crawler_actor.pth'))")
print("agent.critic_local.load_state_dict(torch.load('crawler_critic.pth'))")
print("```")
print()
print("To get TRAINED weights that perform well:")
print("  1. Run Cell 15 in Crawler.ipynb to train")
print("  2. Wait for training to complete (2-8 hours)")
print("  3. Trained checkpoints will be saved automatically")
print()
print("=" * 60)

