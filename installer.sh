#!/bin/bash

PROGRAM_NAME="mycli"

echo "Installing $PROGRAM_NAME..."

chmod +x main.py

sudo ln -sf "$(pwd)/main.py" "/usr/local/bin/$PROGRAM_NAME"

echo "Installation complete."
echo "Run: $PROGRAM_NAME help"
