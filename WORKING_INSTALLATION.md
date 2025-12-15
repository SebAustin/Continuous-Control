# Working Installation Solution

## Problem

The `unityagents` package from PyPI has outdated dependencies (TensorFlow 1.7.1, PyTorch 0.4.0) that are no longer available.

## ✅ WORKING SOLUTION: Install from Udacity Repository

The Udacity Deep Reinforcement Learning repository has a properly configured version with updated dependencies.

### Step-by-Step Instructions:

```bash
# 1. Navigate to your project directory
cd "/Users/shenry/Documents/Personal/Training/Project/Udacity/Deep Reinforcement Learning/Continuous Control/p2_continuous-control"

# 2. Deactivate current environment if active
deactivate

# 3. Remove old environment
rm -rf drlnd

# 4. Create fresh virtual environment with Python 3.10
python3.10 -m venv drlnd
source drlnd/bin/activate

# 5. Upgrade pip
pip install --upgrade pip

# 6. Install PyTorch and basic dependencies first
pip install torch==1.13.1 torchvision numpy matplotlib jupyter ipykernel

# 7. Clone Udacity's DRLND repository (temporary)
cd ..
git clone https://github.com/udacity/deep-reinforcement-learning.git
cd deep-reinforcement-learning/python

# 8. Install the Unity ML-Agents from Udacity's repository
pip install .

# 9. Return to your project directory
cd "../../Continuous Control/p2_continuous-control"

# 10. Verify installation
python -c "from unityagents import UnityEnvironment; print('✓ unityagents installed successfully!')"
```

## Alternative: Install Without TensorFlow

If you don't need TensorFlow (we're only using PyTorch), you can install without strict dependencies:

```bash
# After step 6 above, try:
pip install unityagents --no-deps
pip install grpcio==1.11.0 protobuf==3.5.2 Pillow cloudpickle
```

## Alternative: Use Minimal Requirements

Create a file called `requirements_minimal.txt`:

```txt
torch==1.13.1
numpy>=1.21.0
matplotlib>=3.3.0
jupyter
grpcio==1.11.0
protobuf==3.5.2
Pillow
```

Then:
```bash
pip install -r requirements_minimal.txt
# Manually copy unityagents from Udacity repo if needed
```

## Verification

After installation, test it:

```python
import torch
import numpy as np
from unityagents import UnityEnvironment
print("✓ All imports successful!")
print(f"PyTorch: {torch.__version__}")
print(f"NumPy: {np.__version__}")
```

## What to Do Next

Once installation is complete:

1. Download the Unity Reacher environment (Mac version)
2. Place `Reacher.app` in the project directory
3. Open `Continuous_Control.ipynb` in Jupyter
4. Start training!

## Notes

- You DON'T need TensorFlow for this project (we use PyTorch)
- The Udacity repository method is the most reliable
- The Unity environment file is separate from the Python package
- Once installed, you can use this environment for all DRLND projects

