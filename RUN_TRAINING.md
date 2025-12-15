# How to Run Training and Generate Checkpoint Files

## Current Situation

The Unity environment is currently open in your Jupyter notebook. Unity only allows **one connection at a time**, so we need to close it before running the standalone training script.

## Steps to Generate Checkpoint Files

### Option 1: Close Notebook Environment and Run Training Script (Recommended)

1. **In your Jupyter notebook**, run the last cell:
   ```python
   env.close()
   ```
   This will release the Unity environment.

2. **Run the training script** from terminal:
   ```bash
   cd "/Users/shenry/Documents/Personal/Training/Project/Udacity/Deep Reinforcement Learning/Continuous Control/p2_continuous-control"
   source drlnd/bin/activate
   python train.py
   ```

3. **Wait for training to complete**. The script will:
   - Train for up to 500 episodes (increased from 300)
   - Save checkpoint files when average score reaches 30.0
   - Generate a training plot
   - Expected time: 30-60 minutes depending on hardware

4. **Checkpoint files will be created:**
   - `checkpoint_actor.pth` - trained Actor network weights
   - `checkpoint_critic.pth` - trained Critic network weights

### Option 2: Continue Training in Notebook

If the environment is already open in your notebook:

1. **Increase the number of episodes** and run training again:
   ```python
   # Continue training for more episodes
   scores_new, average_scores_new = ddpg(n_episodes=500, max_t=1000)
   ```

2. The notebook will save checkpoint files automatically when the average score reaches 30.0.

### Option 3: Quick Test with Partially Trained Weights

If you want to test the loading mechanism now (before reaching score 30):

1. **Manually save current weights** in your notebook:
   ```python
   torch.save(agent.actor_local.state_dict(), 'checkpoint_actor.pth')
   torch.save(agent.critic_local.state_dict(), 'checkpoint_critic.pth')
   ```

2. **Load and test** (the agent won't perform optimally but the loading mechanism will work):
   ```python
   agent.actor_local.load_state_dict(torch.load('checkpoint_actor.pth'))
   agent.critic_local.load_state_dict(torch.load('checkpoint_critic.pth'))
   ```

## Why Training is Slow

Your previous training reached only **12.90 average score after 300 episodes**. This is slower than expected. Possible reasons:

1. **Not enough episodes** - DDPG can take 200-400 episodes to converge
2. **Random seed variation** - Different seeds can have different learning curves
3. **Exploration noise decay** - The noise process might need adjustment

The standalone `train.py` script now allows for **500 episodes** which should be sufficient to solve the environment.

## Current Status

- ✅ Training script created: `train.py`
- ✅ Agent implementation: `ddpg_agent.py`
- ✅ Network models: `model.py`
- ⏳ Checkpoint files: Not yet created (training didn't reach target score)
- ⏳ Need to close notebook environment to run standalone training

## Next Steps

Choose one of the options above and follow the steps to generate the checkpoint files!

