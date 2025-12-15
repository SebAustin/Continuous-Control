#!/bin/bash

# Working installation script for Unity ML-Agents without TensorFlow
# We don't need TensorFlow for PyTorch-based projects!

echo "Installing Unity ML-Agents for PyTorch (without TensorFlow)..."

# Install PyTorch and core dependencies
echo "Step 1: Installing PyTorch and core packages..."
pip install torch==1.13.1 numpy matplotlib jupyter ipykernel

# Install Unity ML-Agents dependencies (without TensorFlow)
echo "Step 2: Installing Unity ML-Agents dependencies..."
pip install grpcio==1.11.0 protobuf==3.5.2 Pillow cloudpickle

# Clone Udacity repo if not exists
if [ ! -d "../deep-reinforcement-learning" ]; then
    echo "Step 3: Cloning Udacity repository..."
    cd ..
    git clone https://github.com/udacity/deep-reinforcement-learning.git
    cd "Continuous Control/p2_continuous-control"
fi

# Install unityagents without dependencies
echo "Step 4: Installing unityagents (without strict dependencies)..."
cd ../deep-reinforcement-learning/python
pip install -e . --no-deps

# Return to project directory
cd "../../Continuous Control/p2_continuous-control"

# Test installation
echo "Step 5: Testing installation..."
python -c "from unityagents import UnityEnvironment; import torch; print('✓ SUCCESS! Installation complete!')" && \
echo "✓ You can now run Jupyter and start training!" || \
echo "✗ Installation test failed. Check errors above."

