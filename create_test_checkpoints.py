#!/usr/bin/env python
"""
Create test checkpoint files with initialized (but untrained) weights.
This allows testing the checkpoint loading mechanism in the notebook
while full training runs separately.

Note: These are NOT trained weights - the agent will perform randomly.
They are only for testing the loading mechanism.
"""

import torch
from model import Actor, Critic

# Environment parameters (from Reacher environment)
state_size = 33
action_size = 4
seed = 2

print("=" * 60)
print("Creating Test Checkpoint Files")
print("=" * 60)
print()
print("⚠️  WARNING: These are TEST checkpoints with random weights!")
print("   The agent will NOT perform well with these weights.")
print("   They are only for testing the checkpoint loading mechanism.")
print()

# Create initialized networks
print("1. Creating Actor network...")
actor = Actor(state_size, action_size, seed)
print("   ✅ Actor created")

print("2. Creating Critic network...")
critic = Critic(state_size, action_size, seed)
print("   ✅ Critic created")

# Save the initialized weights
print("3. Saving checkpoint files...")
torch.save(actor.state_dict(), 'checkpoint_actor.pth')
torch.save(critic.state_dict(), 'checkpoint_critic.pth')
print("   ✅ Saved checkpoint_actor.pth")
print("   ✅ Saved checkpoint_critic.pth")

print()
print("=" * 60)
print("Test checkpoints created successfully!")
print("=" * 60)
print()
print("You can now test the loading mechanism in your notebook:")
print("```python")
print("agent.actor_local.load_state_dict(torch.load('checkpoint_actor.pth'))")
print("agent.critic_local.load_state_dict(torch.load('checkpoint_critic.pth'))")
print("```")
print()
print("To get TRAINED weights that perform well:")
print("  1. Close the notebook environment: env.close()")
print("  2. Run: ./train_quick.sh")
print("  3. Wait for training to complete (~30-60 minutes)")
print()
print("=" * 60)

