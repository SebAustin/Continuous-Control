#!/bin/bash
#
# Download Crawler Environment for Mac OSX
#

set -e

echo "=================================================="
echo "  Downloading Crawler Environment"
echo "=================================================="
echo ""

cd "/Users/shenry/Documents/Personal/Training/Project/Udacity/Deep Reinforcement Learning/Continuous Control/p2_continuous-control"

# Check if Crawler.app already exists
if [ -d "Crawler.app" ]; then
    echo "✅ Crawler.app already exists!"
    echo ""
    read -p "Do you want to re-download it? (y/N): " response
    if [[ ! "$response" =~ ^[Yy]$ ]]; then
        echo "Using existing Crawler.app"
        exit 0
    fi
    echo "Removing old Crawler.app..."
    rm -rf Crawler.app
fi

# Download Crawler environment
echo "Downloading Crawler.app.zip from Udacity..."
curl -L -o Crawler.app.zip https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Crawler/Crawler.app.zip

# Unzip
echo ""
echo "Extracting Crawler.app..."
unzip -q Crawler.app.zip

# Clean up
echo "Cleaning up..."
rm Crawler.app.zip

# Verify
if [ -d "Crawler.app" ]; then
    echo ""
    echo "=================================================="
    echo "✅ Crawler.app downloaded and extracted successfully!"
    echo "=================================================="
    echo ""
    echo "Location: $(pwd)/Crawler.app"
    echo ""
else
    echo ""
    echo "❌ Error: Crawler.app not found after extraction"
    exit 1
fi

