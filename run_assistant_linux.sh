#!/bin/bash

# Voice Assistant Launcher for Linux
# This script launches the voice assistant

echo "========================================="
echo "   Voice Assistant for Linux/Ubuntu"
echo "========================================="
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null
then
    echo "Error: Python 3 is not installed!"
    echo "Install it using: sudo apt install python3"
    exit 1
fi

# Check if required packages are installed
echo "Checking dependencies..."

python3 -c "import speech_recognition" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Warning: SpeechRecognition not installed"
    echo "Install it using: pip3 install SpeechRecognition"
fi

python3 -c "import pyttsx3" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Warning: pyttsx3 not installed"
    echo "Install it using: pip3 install pyttsx3"
fi

python3 -c "import pyautogui" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Warning: PyAutoGUI not installed"
    echo "Install it using: pip3 install PyAutoGUI"
fi

echo ""
echo "Starting Voice Assistant..."
echo ""

# Run the assistant
python3 voice_assistant_linux.py

echo ""
echo "========================================="
echo "   Voice Assistant Stopped"
echo "========================================="
