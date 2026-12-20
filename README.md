# The Stilwell Brain

An hopefully faithful recreation of [Vsauce's Stilwell Brain](https://www.youtube.com/watch?v=rA5qnZUXcqo), with an interactive [web UI](https://gianmarcoturchiano.github.io/Stilwell-Brain/).

It's basically a very simple pattern matching system. The *"V1"* and *"V2"* outputs are not actually necessary, but I think that this system is a pretty effective way of demonstrating how low level input features can be merged into increasingly more abstract constructs.

## Setup

```bash
git clone https://github.com/GianmarcoTurchiano/Stilwell-Brain
cd Stilwell-Brain
python -m venv .venv

# On Linux/MacOS
source .venv/bin/activate

# Otherwise on PowerShell (Windows)
.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Usage

```bash
python brain/inference.py samples/7.png 
'The digit depicted in the input image "samples/7.png" is a 7.'
```

## Evaluation

Just for fun, here's how the system fairs against the renowned [MNIST dataset](https://en.wikipedia.org/wiki/MNIST_database).

You can run the tests yourself with the following command.

```bash
python brain/test.py
```

### Results

```
Unmatched: 36.85% (25793 / 70000)

              precision    recall  f1-score   support

           0       0.92      0.27      0.41      3750
           1       0.19      1.00      0.32      4814
           2       0.51      0.04      0.08      4311
           3       0.86      0.21      0.34      5635
           4       0.98      0.26      0.41      3447
           5       0.91      0.21      0.35      3599
           6       0.63      0.29      0.40      4363
           7       0.28      0.65      0.39      2947
           8       0.61      0.22      0.32      6236
           9       0.53      0.37      0.44      5105

    accuracy                           0.35     44207
   macro avg       0.64      0.35      0.35     44207
weighted avg       0.64      0.35      0.34     44207
```