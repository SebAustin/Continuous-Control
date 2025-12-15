# Crawler Environment - Training Guide

## 🦎 About the Crawler Environment

The **Crawler** is an optional challenge environment that is **significantly harder** than the Reacher environment. 

### Environment Description

- **Goal:** Train a creature with four legs to walk forward without falling
- **Agents:** 12 parallel agents (vs. 20 in Reacher)
- **Complexity:** Much more complex than Reacher - requires careful hyperparameter tuning
- **Challenge Level:** Advanced (optional exercise after completing Reacher)

### Key Differences from Reacher

| Aspect | Reacher | Crawler |
|--------|---------|---------|
| **Task** | Reach target with arm | Walk forward |
| **Agents** | 20 | 12 |
| **Difficulty** | Moderate | Very Hard |
| **Target Score** | 30+ | 2000+ |
| **Training Time** | 100-300 episodes | 500-2000+ episodes |
| **State Space** | 33 variables | 129 variables |
| **Action Space** | 4 continuous | 20 continuous |

### State and Action Spaces

The Crawler environment is much more complex:

**State Space:** 129 variables (vs. 33 in Reacher)
- Body positions
- Joint rotations
- Velocities
- Angular velocities
- Ground contact sensors

**Action Space:** 20 continuous values (vs. 4 in Reacher)
- Controls for 4 legs, each with multiple joints
- All actions between -1 and 1

---

## 📋 Setup Complete

✅ **Crawler.app downloaded** (24.8 MB)
✅ **Notebook updated** with training code
✅ **DDPG agent** ready to use (reusing Reacher implementation)
✅ **Checkpoint saving** configured (every 100 episodes + final)

---

## 🚀 How to Train

### Step 1: Initialize Environment

Run Cells 1-7 in `Crawler.ipynb` to:
1. Import packages
2. Load the Crawler.app environment
3. Examine state and action spaces

### Step 2: Optional - Test Random Actions

Run Cell 9 to watch the crawler with random actions (it won't walk well!)

### Step 3: Train with DDPG

Run Cell 15 to start training:
```python
agent = Agent(state_size=state_size, action_size=action_size, random_seed=10, num_agents=num_agents)
scores, average_scores = ddpg()
```

**Expected Training Time:** 2-8 hours (much longer than Reacher)

### Step 4: Plot Results

Run Cell 17 to visualize training progress

### Step 5: Test Trained Agent

Run Cell 19 to load trained weights and watch the smart crawler walk!

---

## ⚙️ Training Configuration

### Checkpoint Strategy

Due to the difficulty of this environment, checkpoints are saved:
- **Every 100 episodes:** `crawler_actor_ep{N}.pth`, `crawler_critic_ep{N}.pth`
- **Final (if target reached):** `crawler_actor.pth`, `crawler_critic.pth`

This allows you to:
- Resume training from intermediate checkpoints
- Test partially trained agents
- Compare progress across episodes

### DDPG Hyperparameters

Using the same hyperparameters as Reacher:
```python
BUFFER_SIZE = 1e6      # replay buffer size
BATCH_SIZE = 128       # minibatch size
GAMMA = 0.99           # discount factor
TAU = 1e-3             # soft update parameter
LR_ACTOR = 1e-4        # actor learning rate
LR_CRITIC = 1e-3       # critic learning rate
UPDATE_EVERY = 20      # update frequency
NUM_UPDATES = 10       # number of learning passes
```

**Note:** These may need adjustment for Crawler! The environment is much harder.

---

## 📊 Expected Results

### Training Progression

The Crawler environment is **much harder** to solve than Reacher:

**Early Episodes (1-100):**
- Random movements
- Falling over frequently
- Negative or very low scores
- This is normal!

**Mid Training (100-300):**
- Learning basic stability
- Some forward movement
- Scores slowly increasing
- Still lots of falling

**Late Training (300-500+):**
- More coordinated movements
- Longer walking sequences
- Scores accelerating upward
- May need 1000+ episodes to reach high scores

### Success Criteria

There's no official "solved" threshold for Crawler, but good targets are:
- **Basic Success:** Average score of 500+
- **Good Performance:** Average score of 1000+
- **Excellent Performance:** Average score of 2000+

---

## 🔧 Troubleshooting

### Training is Very Slow

**This is normal!** Crawler is significantly harder than Reacher.

**Tips:**
1. Be patient - may need 500-1000+ episodes
2. Check intermediate checkpoints (every 100 episodes)
3. Consider adjusting hyperparameters
4. Monitor for any learning progress (even small improvements are good)

### Agent Keeps Falling Over

**Expected behavior in early training.**

**Solutions:**
1. Continue training - stability takes time to learn
2. Consider increasing exploration (noise parameters)
3. Try different random seeds
4. Adjust learning rates if no improvement after 200+ episodes

### Out of Memory

With 129 state variables and 12 agents:

**Solutions:**
1. Reduce `BATCH_SIZE` (try 64 or 32)
2. Reduce `BUFFER_SIZE` (try 5e5)
3. Close other applications
4. Train for fewer episodes at a time

### Hyperparameter Tuning

If training isn't progressing after 300+ episodes:

**Try adjusting:**
- `LR_ACTOR`: Try 5e-5 or 2e-4
- `LR_CRITIC`: Try 5e-4 or 2e-3
- `BATCH_SIZE`: Try 64, 128, or 256
- `UPDATE_EVERY`: Try 10 or 40
- Random seed: Try 0, 1, 2, 10, 42

---

## 📁 Output Files

After training, you'll have:

| File | Description |
|------|-------------|
| `crawler_actor_ep{N}.pth` | Actor weights at episode N (every 100) |
| `crawler_critic_ep{N}.pth` | Critic weights at episode N (every 100) |
| `crawler_actor.pth` | Final actor weights (if target reached) |
| `crawler_critic.pth` | Final critic weights (if target reached) |
| `crawler_training_plot.png` | Training progress visualization |

---

## 🎯 Quick Start Checklist

- [x] Download Crawler.app
- [x] Update notebook file path
- [x] Add training code
- [ ] Run Cells 1-7 to initialize
- [ ] Run Cell 15 to start training
- [ ] Wait for training to complete (2-8 hours)
- [ ] Plot results and test agent

---

## 💡 Tips for Success

1. **Be Patient:** Crawler is MUCH harder than Reacher
2. **Save Often:** Checkpoints saved every 100 episodes
3. **Monitor Progress:** Even slow improvement is good
4. **Test Intermediate:** Load checkpoints from different episodes
5. **Experiment:** Try different hyperparameters if stuck
6. **GPU Recommended:** Training will be significantly faster

---

## 🔗 Resources

- [Unity ML-Agents Crawler Documentation](https://github.com/Unity-Technologies/ml-agents/blob/master/docs/Learning-Environment-Examples.md#crawler)
- [DDPG Paper](https://arxiv.org/abs/1509.02971)
- [Reacher Training Results](Report.md) (for comparison)

---

**Status:** ✅ Ready to train!

Run `Crawler.ipynb` and start training. Good luck with this challenging environment! 🦎

