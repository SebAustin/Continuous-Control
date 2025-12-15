# Installation Guide for Continuous Control Project

## Issue with Unity ML-Agents

The `unityagents` package has compatibility issues with modern Python versions (3.11+). Here are the recommended solutions:

## Solution 1: Use Python 3.8-3.10 (Recommended)

The Unity ML-Agents v0.4.0 works best with Python 3.6-3.10.

### Steps:

1. **Install Python 3.10** (if you don't have it)
   
   On Mac using Homebrew:
   ```bash
   brew install python@3.10
   ```

2. **Create virtual environment with Python 3.10:**
   ```bash
   python3.10 -m venv drlnd
   source drlnd/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install torch==1.10.0 numpy matplotlib jupyter
   pip install unityagents
   ```

## Solution 2: Install from Udacity DRLND Repository (RECOMMENDED)

The Udacity repository has a properly configured version with fixed dependencies. **This is the most reliable method.**

```bash
# Navigate to parent directory
cd "/Users/shenry/Documents/Personal/Training/Project/Udacity/Deep Reinforcement Learning/Continuous Control"

# Clone the Udacity repository (if not already done)
git clone https://github.com/udacity/deep-reinforcement-learning.git

# Install PyTorch first
pip install torch==1.13.1 numpy matplotlib jupyter

# Install the Unity ML-Agents package from Udacity
cd deep-reinforcement-learning/python
pip install .

# Return to project directory
cd "../Continuous Control/p2_continuous-control"

# Verify installation
python -c "from unityagents import UnityEnvironment; print('Success!')"
```

**Why this works:** The Udacity repository has updated the dependencies to be compatible with modern systems, while PyPI still has the old version with outdated requirements.

## Solution 3: Manual Installation of Dependencies

If you can't install `unityagents`, you can install its dependencies manually:

```bash
pip install torch numpy matplotlib jupyter
pip install Pillow grpcio protobuf pyyaml
```

Then try installing unityagents from source:
```bash
pip install git+https://github.com/Unity-Technologies/ml-agents.git@0.4.0b#subdirectory=python
```

## Solution 4: Use Conda (Alternative)

Conda can handle older package versions better:

```bash
# Create conda environment with Python 3.8
conda create -n drlnd python=3.8
conda activate drlnd

# Install PyTorch
conda install pytorch torchvision -c pytorch

# Install other packages
pip install unityagents jupyter matplotlib numpy
```

## Verification

After installation, verify the setup:

```python
import torch
import numpy as np
import matplotlib.pyplot as plt
from unityagents import UnityEnvironment

print("✓ All packages imported successfully!")
print(f"PyTorch version: {torch.__version__}")
print(f"NumPy version: {np.__version__}")
```

## Current Issue: Python 3.14

You're using Python 3.14, which is too new for the `unityagents` package. **I strongly recommend using Solution 1 or Solution 4 with Python 3.8-3.10.**

## Quick Fix (Try This First)

```bash
# Deactivate current environment
deactivate

# Remove the incompatible environment
rm -rf drlnd

# Create new environment with Python 3.10
python3.10 -m venv drlnd
source drlnd/bin/activate

# Install dependencies
pip install --upgrade pip
pip install torch==1.10.0 numpy==1.21.0 matplotlib jupyter

# Try installing unityagents
pip install unityagents
```

If this still fails, proceed with Solution 2 (Udacity repository method).

## Notes

- The Unity ML-Agents Toolkit v0.4.0 is specifically required for Udacity projects
- Newer versions of ml-agents have different APIs and won't work with the provided Unity environment
- Python 3.8-3.10 provides the best compatibility
- Once installed, you don't need to reinstall for each project

## Troubleshooting

**Error: "FileNotFoundError: requirements.txt"**
- This means the unityagents package is broken on your Python version
- Use Solution 1 with Python 3.10 or Solution 2 (Udacity repo)

**Error: "No module named 'unityagents'"**
- Installation failed, try alternative methods above
- Verify you're in the correct virtual environment

**Error: CUDA/GPU issues**
- Install CPU-only PyTorch: `pip install torch==1.10.0+cpu -f https://download.pytorch.org/whl/torch_stable.html`

