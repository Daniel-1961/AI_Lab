# Artificial Intelligence Lab

Python scripts and Jupyter notebooks for AI lab exercises.

## Lab exercises

| Lab | File | Topics |
| --- | --- | --- |
| 01 | [lab01Ugr1961_16.py](lab01Ugr1961_16.py) | Grade analysis, student records, a rule-based traffic agent, and text analysis |
| 02 | [lab02Ugr1961_16.ipynb](lab02Ugr1961_16.ipynb) | Campus energy monitoring with NumPy, pandas, Matplotlib, and missing-value handling |
| 03 | [lab03.ipynb](lab03.ipynb) | Student performance prediction using decision trees, evaluation, and tree-depth comparisons |
| 04 | [LAB_04.ipynb](LAB_04.ipynb) | PEAS, simple reflex and model-based classroom ventilation agents |

[hello.py](hello.py) contains additional text analysis and breadth-first search practice. Its `top_three` definition is currently commented out, so running the script raises a `NameError` until that definition is restored.

## Setup

Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows, activate it with `.venv\Scripts\activate` instead.

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the exercises

Run Lab 01 from the terminal:

```bash
python lab01Ugr1961_16.py
```

Open the `.ipynb` files in VS Code with the Python and Jupyter extensions, select the `.venv` Python interpreter as the notebook kernel, and run the cells from top to bottom.

## Dependencies

- NumPy
- pandas
- Matplotlib
- ipykernel
- scikit-learn

Dependencies are listed in [requirements.txt](requirements.txt). The virtual environment, Python caches, and notebook checkpoints are excluded from Git through [.gitignore](.gitignore).
