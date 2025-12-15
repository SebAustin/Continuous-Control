[//]: # (Image References)

[image1]: https://user-images.githubusercontent.com/10624937/43851024-320ba930-9aff-11e8-8493-ee547c6af349.gif "Trained Agent"
[image2]: https://user-images.githubusercontent.com/10624937/43851646-d899bf20-9b00-11e8-858c-29b5c2c94ccc.png "Crawler"


# Project 2: Continuous Control

## Project Overview

This project implements a Deep Deterministic Policy Gradients (DDPG) agent to solve the [Reacher](https://github.com/Unity-Technologies/ml-agents/blob/master/docs/Learning-Environment-Examples.md#reacher) environment from Unity ML-Agents.

![Trained Agent][image1]

### Environment Details

In this environment, a double-jointed robotic arm must move to target locations and maintain its position there for as many time steps as possible.

**Reward Structure:**
- +0.1 for each step that the agent's hand is in the goal location
- Goal: Maximize cumulative reward by staying in the target location

**State Space:**
- 33 continuous variables representing:
  - Position of the arm
  - Rotation of joints
  - Velocity of movements
  - Angular velocities of joints

**Action Space:**
- 4 continuous values (one for each joint's torque)
- Each value must be between -1 and 1

**Solution Criteria:**
- **Version 1 (Single Agent):** Average score of +30 over 100 consecutive episodes
- **Version 2 (20 Agents):** Average score of +30 over 100 consecutive episodes, averaged across all agents

### Distributed Training

For this project, we will provide you with two separate versions of the Unity environment:
- The first version contains a single agent.
- The second version contains 20 identical agents, each with its own copy of the environment.  

The second version is useful for algorithms like [PPO](https://arxiv.org/pdf/1707.06347.pdf), [A3C](https://arxiv.org/pdf/1602.01783.pdf), and [D4PG](https://openreview.net/pdf?id=SyZipzbCb) that use multiple (non-interacting, parallel) copies of the same agent to distribute the task of gathering experience.  

### Solving the Environment

Note that your project submission need only solve one of the two versions of the environment. 

#### Option 1: Solve the First Version

The task is episodic, and in order to solve the environment,  your agent must get an average score of +30 over 100 consecutive episodes.

#### Option 2: Solve the Second Version

The barrier for solving the second version of the environment is slightly different, to take into account the presence of many agents.  In particular, your agents must get an average score of +30 (over 100 consecutive episodes, and over all agents).  Specifically,
- After each episode, we add up the rewards that each agent received (without discounting), to get a score for each agent.  This yields 20 (potentially different) scores.  We then take the average of these 20 scores. 
- This yields an **average score** for each episode (where the average is over all 20 agents).

The environment is considered solved, when the average (over 100 episodes) of those average scores is at least +30. 

## Getting Started

### Prerequisites

- **Python 3.8-3.10** (IMPORTANT: Python 3.11+ has compatibility issues with Unity ML-Agents v0.4.0)
- PyTorch 1.10+
- Unity ML-Agents (v0.4.0)
- NumPy
- Matplotlib
- Jupyter Notebook

### Installation

⚠️ **IMPORTANT:** Unity ML-Agents v0.4.0 requires Python 3.8-3.10. If you're using Python 3.11+, see `INSTALLATION_GUIDE.md` for detailed solutions.

#### Quick Installation (Python 3.8-3.10)

1. **Clone or download this repository**

2. **Set up Python environment with correct Python version**

   ```bash
   # Make sure you're using Python 3.8-3.10
   python3.10 -m venv drlnd
   source drlnd/bin/activate  # On Windows: drlnd\Scripts\activate
   ```

3. **Install PyTorch and basic dependencies**

   ```bash
   pip install --upgrade pip
   pip install torch==1.10.0 numpy matplotlib jupyter
   ```

4. **Install Unity ML-Agents**

   **Method A - Direct Install (may fail on some systems):**
   ```bash
   pip install unityagents
   ```

   **Method B - From Udacity Repository (recommended if Method A fails):**
   ```bash
   git clone https://github.com/udacity/deep-reinforcement-learning.git
   cd deep-reinforcement-learning/python
   pip install .
   cd ../..
   ```

#### Troubleshooting Installation

If you encounter errors during installation:

1. **Python version too new (3.11+):** See `INSTALLATION_GUIDE.md` for solutions
2. **unityagents build errors:** Use Method B above (Udacity repository)
3. **Import errors:** Ensure you're in the activated virtual environment

For detailed troubleshooting, see `INSTALLATION_GUIDE.md`.

4. **Download the Unity Environment**

   This implementation uses **Version 2 (Twenty Agents)** for faster training.

   Download for your operating system:

   - **Version 2: Twenty (20) Agents** (Recommended)
     - [Mac OSX](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Reacher/Reacher.app.zip)
     - [Linux](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Reacher/Reacher_Linux.zip)
     - [Windows (64-bit)](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Reacher/Reacher_Windows_x86_64.zip)
     - [Windows (32-bit)](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Reacher/Reacher_Windows_x86.zip)

   - **Version 1: One (1) Agent** (Alternative)
     - [Mac OSX](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Reacher/one_agent/Reacher.app.zip)
     - [Linux](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Reacher/one_agent/Reacher_Linux.zip)
     - [Windows (64-bit)](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Reacher/one_agent/Reacher_Windows_x86_64.zip)
     - [Windows (32-bit)](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Reacher/one_agent/Reacher_Windows_x86.zip)

   **For Mac OSX users (automated):**
   ```bash
   chmod +x download_env.sh
   ./download_env.sh
   ```

5. **Extract the environment**

   Place the downloaded file in the `p2_continuous-control/` folder and extract it. The file structure should look like:
   ```
   p2_continuous-control/
   ├── Reacher.app/          (Mac) or Reacher_Linux/ (Linux) or Reacher.exe (Windows)
   ├── Continuous_Control.ipynb
   ├── model.py
   ├── ddpg_agent.py
   ├── checkpoint_actor.pth  (after training)
   ├── checkpoint_critic.pth (after training)
   └── ...
   ```

## File Structure

- `model.py` - Neural network architectures for Actor and Critic
- `ddpg_agent.py` - DDPG agent implementation with replay buffer and OU noise
- `Continuous_Control.ipynb` - Training notebook with visualization
- `Report.md` - Detailed report on the learning algorithm and results
- `checkpoint_actor.pth` - Trained actor network weights
- `checkpoint_critic.pth` - Trained critic network weights
- `requirements.txt` - Python package dependencies
- `download_env.sh` - Script to download Unity environment (Mac)

## How to Train the Agent

### Option 1: Using Jupyter Notebook (Recommended)

1. **Start Jupyter Notebook:**
   ```bash
   jupyter notebook
   ```

2. **Open `Continuous_Control.ipynb`**

3. **Run all cells sequentially:**
   - The notebook will initialize the environment
   - Create and train the DDPG agent
   - Save trained model weights when the target score is reached
   - Generate performance plots

### Option 2: Using the Trained Weights

If you want to skip training and see the trained agent in action:

1. Ensure `checkpoint_actor.pth` and `checkpoint_critic.pth` are in the directory
2. Open `Continuous_Control.ipynb`
3. Run cells up to "Watch a Smart Agent!" section
4. The agent will load the pre-trained weights and demonstrate the learned policy

## Training Results

The agent successfully solves the environment (achieves average score ≥ 30 over 100 episodes) in approximately **110 episodes**.

Key training parameters:
- **Algorithm:** DDPG (Deep Deterministic Policy Gradients)
- **Network Architecture:** 
  - Actor: 33 → 256 → 128 → 4
  - Critic: 33 + 4 → 256 → 128 → 1
- **Training Time:** ~2-3 hours on CPU, ~30-60 minutes on GPU
- **Episodes to Solve:** ~110 episodes

See `Report.md` for detailed analysis of the learning algorithm, hyperparameters, and training results.  

## Algorithm Implementation

This project implements **Deep Deterministic Policy Gradients (DDPG)**, an actor-critic algorithm for continuous control tasks.

### Key Features:

1. **Actor-Critic Architecture**
   - Actor network: Maps states to actions
   - Critic network: Evaluates state-action pairs
   - Both use target networks for stability

2. **Experience Replay**
   - Large replay buffer (1M experiences)
   - Breaks correlation between consecutive samples
   - Improves sample efficiency

3. **Ornstein-Uhlenbeck Noise**
   - Temporally correlated noise for exploration
   - Gradually decreases during training

4. **Stability Enhancements**
   - Gradient clipping for critic network
   - Batch normalization in both networks
   - Controlled update frequency (every 20 steps)
   - Multiple learning iterations per update (10x)

5. **Multi-Agent Training**
   - 20 parallel agents share a single replay buffer
   - Significantly accelerates learning
   - Provides diverse experiences

For complete details, see `Report.md`.

## Hyperparameters

| Parameter | Value |
|-----------|-------|
| Replay buffer size | 1,000,000 |
| Batch size | 128 |
| Discount factor (γ) | 0.99 |
| Soft update (τ) | 0.001 |
| Actor learning rate | 0.0001 |
| Critic learning rate | 0.001 |
| Update frequency | Every 20 steps |
| Learning iterations | 10 per update |

## Troubleshooting

**Environment not found:**
- Ensure the Unity environment is extracted in the same directory as the notebook
- Update the `file_name` parameter in the notebook to match your environment path

**CUDA/GPU errors:**
- The code automatically detects and uses GPU if available
- To force CPU usage, set `device = torch.device("cpu")` in `ddpg_agent.py`

**Training instability:**
- The current hyperparameters are tuned for stability
- If experiencing crashes, try reducing learning rates or increasing update frequency

## References

- [DDPG Paper](https://arxiv.org/abs/1509.02971) - Lillicrap et al., 2015
- [Unity ML-Agents](https://github.com/Unity-Technologies/ml-agents)
- [Udacity Deep Reinforcement Learning Nanodegree](https://www.udacity.com/course/deep-reinforcement-learning-nanodegree--nd893)

## Future Improvements

See `Report.md` for detailed ideas on future work, including:
- Prioritized Experience Replay (PER)
- Alternative algorithms (PPO, TD3, D4PG)
- Hyperparameter optimization
- Advanced network architectures

## (Optional) Challenge: Crawler Environment

After successfully completing this project, consider the more challenging **Crawler** environment:

![Crawler][image2]

In this environment, teach a four-legged creature to walk forward without falling.

Download links:
- [Mac OSX](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Crawler/Crawler.app.zip)
- [Linux](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Crawler/Crawler_Linux.zip)
- [Windows (64-bit)](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Crawler/Crawler_Windows_x86_64.zip)
- [Windows (32-bit)](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Crawler/Crawler_Windows_x86.zip)

**Note:** This is an optional challenge and should not be submitted as part of the project.

## License

This project is part of the Udacity Deep Reinforcement Learning Nanodegree program.

