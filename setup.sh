#!/usr/bin/env bash

set -e  # Exit on error

echo "Creating virtual environment..."
python3 -m venv venv

echo "Activating virtual environment..."
source venv/bin/activate

echo "Upgrading pip..."
pip install --upgrade pip

echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "Setup complete."
echo "To activate the environment later, run:"
echo "source venv/bin/activate"
echo ""
echo "Start the app with:"
echo "python3 main.py"
