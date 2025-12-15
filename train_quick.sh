#!/bin/bash
#
# Quick Training Script for DDPG Agent
# This script checks if the environment is available and runs training
#

set -e  # Exit on error

echo "=================================================="
echo "  DDPG Training - Unity Reacher Environment"
echo "=================================================="
echo ""

# Navigate to project directory
cd "/Users/shenry/Documents/Personal/Training/Project/Udacity/Deep Reinforcement Learning/Continuous Control/p2_continuous-control"

# Activate virtual environment
echo "1. Activating virtual environment..."
source drlnd/bin/activate

# Check if checkpoint files already exist
if [ -f "checkpoint_actor.pth" ] && [ -f "checkpoint_critic.pth" ]; then
    echo ""
    echo "⚠️  Checkpoint files already exist!"
    echo "    - checkpoint_actor.pth"
    echo "    - checkpoint_critic.pth"
    echo ""
    read -p "Do you want to overwrite them and retrain? (y/N): " response
    if [[ ! "$response" =~ ^[Yy]$ ]]; then
        echo "Training cancelled. Using existing checkpoints."
        exit 0
    fi
    echo "Removing old checkpoints..."
    rm checkpoint_actor.pth checkpoint_critic.pth
fi

# Check if Jupyter is running
echo ""
echo "2. Checking for running Jupyter notebook..."
if pgrep -f "jupyter-notebook" > /dev/null; then
    echo ""
    echo "⚠️  WARNING: Jupyter notebook is currently running!"
    echo "   The Unity environment may be locked."
    echo ""
    echo "   Please close the environment in your notebook by running:"
    echo "      env.close()"
    echo ""
    read -p "Have you closed the environment? (y/N): " response
    if [[ ! "$response" =~ ^[Yy]$ ]]; then
        echo "Please close the environment first, then run this script again."
        exit 1
    fi
fi

# Run training
echo ""
echo "3. Starting training..."
echo "   This will take approximately 30-60 minutes."
echo "   Training will stop when average score >= 30.0"
echo "=================================================="
echo ""

python train.py

echo ""
echo "=================================================="
echo "  Training Complete!"
echo "=================================================="
echo ""

# Check if checkpoints were created
if [ -f "checkpoint_actor.pth" ] && [ -f "checkpoint_critic.pth" ]; then
    echo "✅ Checkpoint files successfully created:"
    echo "   - checkpoint_actor.pth"
    echo "   - checkpoint_critic.pth"
    echo ""
    echo "You can now run the testing cell in your notebook!"
else
    echo "⚠️  Checkpoint files were not created."
    echo "   Training may not have reached the target score of 30.0"
    echo "   Check training_plot.png for progress."
fi

echo ""
echo "=================================================="

