# Quick Start Guide

## Step 1: Create Virtual Environment

```bash
python3 -m venv venv
```

## Step 2: Activate Virtual Environment

**On macOS/Linux:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

## Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## Step 4: Start Jupyter Lab

```bash
jupyter lab
```

This will open Jupyter Lab in your browser.

## Step 5: Open the Getting Started Notebook

1. Navigate to the `notebooks/` folder
2. Open `01_getting_started.ipynb`
3. Run the cells to see examples of sports science data analysis

## Alternative: Use Setup Script

You can also use the automated setup script:

```bash
bash scripts/setup_env.sh
```

## Next Steps

1. Place your sports science data files in `data/raw/`
2. Create new notebooks in `notebooks/` for your analyses
3. Use `scripts/example_analysis.py` as a template for Python scripts

## Common Commands

- **Deactivate virtual environment**: `deactivate`
- **List installed packages**: `pip list`
- **Update a package**: `pip install --upgrade package_name`
- **Export environment**: `pip freeze > requirements.txt`

## Troubleshooting

- **Jupyter not found**: Make sure you've activated the virtual environment and installed requirements
- **Import errors**: Verify all packages are installed: `pip install -r requirements.txt`
- **Kernel issues**: Install the kernel: `python -m ipykernel install --user --name=sports-science`



