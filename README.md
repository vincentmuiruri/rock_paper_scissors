# 🪨📄✂️ Rock, Paper, Scissors

A browser game built with Python and Streamlit.

## Features
- Play against the computer, with a live scoreboard and round history
- Match modes: first to 3, 5 or 10, or endless
- Winning moves rain down the screen

## Project structure
```
rock_paper_scissors/
├── app.py                 # Streamlit user interface
├── game.py                # Game rules (no UI code)
├── tests/test_game.py     # Tests for the rules
├── requirements.txt       # Needed to run and deploy
├── requirements-dev.txt   # Adds pytest for local testing
├── pytest.ini
├── .gitignore
├── .streamlit/config.toml # Theme and settings
├── .vscode/               # Run, test and extension settings
└── README.md
```

## Run locally (Windows, VS Code)
You need Python 3.10 or newer. Open this folder with **File > Open Folder**,
then open a terminal with **Terminal > New Terminal**.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

The game opens at http://localhost:8501. Press `Ctrl+C` in the terminal to stop it.

To use the F5 key, first run **Python: Select Interpreter** from the Command
Palette (`Ctrl+Shift+P`) and choose `.venv`.

On macOS or Linux, use `python3 -m venv .venv` and `.venv/bin/python`.

## Run the tests
```powershell
.\.venv\Scripts\python.exe -m pytest
```

## Deploy to Streamlit Community Cloud
1. Create an empty repository on GitHub named `rock_paper_scissors`
   (do not add a README there).
2. In the VS Code terminal, replace `YOUR_USERNAME` and run:
```powershell
git init
git add .
git commit -m "Rock, Paper, Scissors game"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/rock_paper_scissors.git
git push -u origin main
```
3. Go to https://share.streamlit.io and sign in with GitHub.
4. Click **Create app**, choose to deploy from GitHub, then select the
   repository, branch `main` and main file `app.py`.
5. Click **Deploy** and share the URL.

Later changes: `git add .`, `git commit -m "message"`, `git push`.
The deployed app updates from GitHub.
