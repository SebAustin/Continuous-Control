#!/bin/bash

# Download Unity Reacher Environment (20 Agents) for Mac OSX
# This script downloads and extracts the Unity environment

echo "Downloading Unity Reacher Environment (20 Agents) for Mac OSX..."

# Download the environment
curl -L -o Reacher.zip https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Reacher/Reacher.app.zip

# Extract the zip file
echo "Extracting environment..."
unzip -q Reacher.zip

# Clean up
rm Reacher.zip

echo "Environment setup complete! The Reacher.app is now available."
echo "You can now run the training notebook."

