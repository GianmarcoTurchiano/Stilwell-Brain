# Stilwell Brain

WIP recreation of [Vsauce's Stilwell Brain](https://www.youtube.com/watch?v=rA5qnZUXcqo) with an interactive [web UI](https://gianmarcoturchiano.github.io/Stilwell-Brain/).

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

### Overall Performance

| Metric | Train Dataset | Test Dataset |
| --- | --- | --- |
| **Accuracy** | 21.55% (12928 / 60000) | 23.73% (2373 / 10000) |
| **Unclassified** | 37.11% (22268 / 60000) | 35.25% (3525 / 10000) |

### Class-wise Accuracy

| Digit | Train Accuracy | Train Samples | Test Accuracy | Test Samples |
| --- | --- | --- | --- | --- |
| **0** | 13.86% | 821 / 5923 | 17.76% | 174 / 980 |
| **1** | 60.40% | 4072 / 6742 | 63.79% | 724 / 1135 |
| **2** | 2.62% | 156 / 5958 | 3.10% | 32 / 1032 |
| **3** | 17.27% | 1059 / 6131 | 14.85% | 150 / 1010 |
| **4** | 12.44% | 727 / 5842 | 15.58% | 153 / 982 |
| **5** | 12.34% | 669 / 5421 | 11.66% | 104 / 892 |
| **6** | 17.74% | 1050 / 5918 | 22.86% | 219 / 958 |
| **7** | 26.29% | 1647 / 6265 | 27.33% | 281 / 1028 |
| **8** | 19.35% | 1132 / 5851 | 22.28% | 217 / 974 |
| **9** | 26.81% | 1595 / 5949 | 31.62% | 319 / 1009 |