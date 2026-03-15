#!/usr/bin/env python3
"""
Script to fix kernel selection for Jupyter notebooks.
This ensures the notebook uses the correct virtual environment.
"""

import json
import sys
import os

def update_notebook_kernel(notebook_path, kernel_name="sports-science"):
    """Update notebook metadata to use the specified kernel."""
    try:
        with open(notebook_path, 'r') as f:
            notebook = json.load(f)
        
        # Update kernel metadata
        if 'metadata' not in notebook:
            notebook['metadata'] = {}
        
        if 'kernelspec' not in notebook['metadata']:
            notebook['metadata']['kernelspec'] = {}
        
        notebook['metadata']['kernelspec']['name'] = kernel_name
        notebook['metadata']['kernelspec']['display_name'] = "Python (Sports Science)"
        notebook['metadata']['kernelspec']['language'] = "python"
        
        # Save updated notebook
        with open(notebook_path, 'w') as f:
            json.dump(notebook, f, indent=1)
        
        print(f"✓ Updated {notebook_path} to use kernel: {kernel_name}")
        return True
    except Exception as e:
        print(f"✗ Error updating notebook: {e}")
        return False

if __name__ == "__main__":
    notebook_path = "main.ipynb"
    if os.path.exists(notebook_path):
        update_notebook_kernel(notebook_path)
    else:
        print(f"Notebook {notebook_path} not found")


