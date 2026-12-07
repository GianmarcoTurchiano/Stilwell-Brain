# Stilwell Brain

WIP recreation of [Vsauce's Stilwell Brain](https://www.youtube.com/watch?v=rA5qnZUXcqo).

## Setup

```bash
git clone https://github.com/GianmarcoTurchiano/Stilwell-Brain
cd Stilwell-Brain
python -m venv .venv

# On Linux/MacOS
source .venv/bin/activate

# Otherwise, on PowerShell (Windows)
.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Usage

```bash
python brain/inference.py samples/7.png 
'The digit depicted in the input image "samples/7.png" is a 7.'
```