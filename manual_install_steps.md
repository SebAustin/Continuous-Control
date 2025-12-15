# Manual Installation Steps (NO TensorFlow Required)

## Why This Works

**You don't need TensorFlow for this project!** We're using PyTorch, but the `unityagents` package lists TensorFlow as a dependency even though it's optional. We'll install it without strict dependencies.

## Step-by-Step Manual Installation

### 1. Install Core Packages
```bash
cd "/Users/shenry/Documents/Personal/Training/Project/Udacity/Deep Reinforcement Learning/Continuous Control/p2_continuous-control"
source drlnd/bin/activate
pip install torch==1.13.1 numpy matplotlib jupyter ipykernel
```

### 2. Install Unity ML-Agents Dependencies
```bash
pip install grpcio==1.11.0 protobuf==3.5.2 Pillow cloudpickle
```

### 3. Clone Udacity Repository (if not done)
```bash
cd ..
git clone https://github.com/udacity/deep-reinforcement-learning.git
```

### 4. Install unityagents WITHOUT Dependencies
```bash
cd deep-reinforcement-learning/python
pip install -e . --no-deps
```

### 5. Return to Project and Test
```bash
cd "../../Continuous Control/p2_continuous-control"
python -c "from unityagents import UnityEnvironment; import torch; print('SUCCESS!')"
```

## Alternative: Use Pre-built Wheel

If the above still fails, create a minimal unityagents wrapper:

```bash
# Create a local unityagents package
mkdir -p local_packages/unityagents
cd local_packages/unityagents

# Copy only the necessary files from Udacity repo
cp -r ../../deep-reinforcement-learning/python/unityagents/* .

# Install in development mode
cd ../..
pip install -e local_packages/unityagents --no-deps
```

## Quick Script Installation

Run the automated script:
```bash
chmod +x install_unityagents.sh
./install_unityagents.sh
```

## Verify Installation

```python
# Run this in Python
import sys
print("Python:", sys.version)

import torch
print("✓ PyTorch:", torch.__version__)

import numpy as np
print("✓ NumPy:", np.__version__)

from unityagents import UnityEnvironment
print("✓ Unity ML-Agents: imported successfully!")
```

## If You Still Get Errors

The `--no-deps` flag is crucial! It tells pip to install the package without checking/installing dependencies. Since we've manually installed what we need (PyTorch, grpcio, etc.), we don't need the outdated TensorFlow.

### Check that you ran with `--no-deps`:
```bash
pip show unityagents
# Should show it's installed

# If it tried to install tensorflow, uninstall and retry:
pip uninstall unityagents
cd ../deep-reinforcement-learning/python
pip install -e . --no-deps  # Note the --no-deps flag!
```

## Why --no-deps Works

- `--no-deps`: Installs the package but ignores dependency requirements
- We manually installed the dependencies we actually need (not TensorFlow)
- The unityagents code works fine without TensorFlow for PyTorch projects
- TensorFlow is only listed as a dependency for completeness, not necessity

## Next Steps After Installation

1. Download Unity Reacher environment for Mac
2. Place `Reacher.app` in project directory  
3. Open `Continuous_Control.ipynb`
4. Run the cells and start training!

