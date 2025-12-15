# Training Instructions

## Prerequisites

Before training, ensure you have:

1. Downloaded the Unity Reacher environment (20 agents) for Mac OSX
2. Installed all required dependencies from `requirements.txt`

## Running the Training

### Option 1: Using the Jupyter Notebook (Recommended)

1. Start Jupyter Notebook:
```bash
jupyter notebook
```

2. Open `Continuous_Control.ipynb`

3. Run all cells in order. The training will:
   - Load the Unity environment
   - Initialize the DDPG agent with 20 parallel agents
   - Train until the average score reaches 30+ over 100 consecutive episodes
   - Save the trained model weights to `checkpoint_actor.pth` and `checkpoint_critic.pth`
   - Generate a training plot saved as `training_plot.png`

### Option 2: Command Line

If you prefer to download the environment using the provided script:

```bash
chmod +x download_env.sh
./download_env.sh
```

## Expected Training Time

With the 20-agent version and the optimized DDPG implementation:
- Expected episodes to solve: ~110-130 episodes
- Training time: 2-3 hours on CPU, 30-60 minutes on GPU
- Memory usage: ~4-6 GB RAM

## Training Parameters

The DDPG agent uses these hyperparameters (defined in `ddpg_agent.py`):
- Buffer size: 1,000,000
- Batch size: 128
- Gamma (discount): 0.99
- Tau (soft update): 0.001
- Learning rate (actor): 0.0001
- Learning rate (critic): 0.001
- Update frequency: Every 20 timesteps
- Updates per step: 10 learning iterations

## Monitoring Training

During training, you'll see output like:
```
Episode 10   Average Score: 2.45   Score: 3.12
Episode 20   Average Score: 5.67   Score: 7.89
...
Episode 110  Average Score: 30.15  Score: 35.42

Environment solved in 10 episodes!  Average Score: 30.15
```

The environment is considered solved when the average score over the last 100 episodes reaches 30.0 or higher.

