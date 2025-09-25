# 🎮 Hangman (Tkinter)

A simple Hangman Game built with Python Tkinter for the GUI. The project includes an executable file so you can play without needing to install Python or dependencies.

## 📂 Project Structure
HangMan
- Hangman              # Improved
- HangMan(tkinter)
  - dist/ hangman.exe     # Executable file to run the game
  - hangman.py             # Main Python source code
  - words.txt              # Word list used in the game
  - stats.txt              # Game statistics file (created/updated during play)

- HangMan 1            # First Ver.
- HangMan_Commented    # Commented Codes
- README.md            # Documentation

## ▶️ How to Run
Option 1: Run the Executable

  Navigate to the dist/ folder.

  Double-click hangman.exe to start the game.

  Path: HangMan(tkinter)/dist/hangman.exe

  No Python installation required.

Option 2: Run from Source

  Make sure you have Python 3.10+ installed.

  Install Tkinter (usually bundled with Python).
  
  Run the game:

    python hangman.py

## 🎯 Features

Classic Hangman gameplay with word guessing.

Tkinter GUI with visual hangman stages.

Keeps track of wins/losses in stats.txt.

Customizable word list in words.txt.

## 🛠️ Requirements (for source code)

Python 3.10+

Tkinter (included in standard Python)

## 📌 Notes

Ensure words.txt is in the same directory as hangman.py or packaged with the .exe.

stats.txt will be automatically generated after your first game if it doesn’t exist.

## 📜 License

This project is for educational and personal use. Feel free to modify and improve!
