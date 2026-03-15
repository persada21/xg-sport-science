#!/usr/bin/env python3
"""
Script to verify the Python environment setup for sports science data analysis.
Run this to check if all packages are installed correctly.
"""

import sys
import subprocess

def check_package(package_name, import_name=None):
    """Check if a package is installed and return its version."""
    if import_name is None:
        import_name = package_name
    
    try:
        module = __import__(import_name)
        version = getattr(module, '__version__', 'installed (no version)')
        return True, version
    except ImportError:
        return False, None

def main():
    print("=" * 60)
    print("Sports Science Data Analysis - Environment Check")
    print("=" * 60)
    print(f"\nPython executable: {sys.executable}")
    print(f"Python version: {sys.version}")
    print("\n" + "-" * 60)
    print("Checking required packages...")
    print("-" * 60)
    
    packages = [
        ('pandas', 'pandas'),
        ('numpy', 'numpy'),
        ('matplotlib', 'matplotlib'),
        ('seaborn', 'seaborn'),
        ('scipy', 'scipy'),
        ('scikit-learn', 'sklearn'),
        ('jupyter', 'jupyter'),
        ('ipykernel', 'ipykernel'),
    ]
    
    all_ok = True
    for package_name, import_name in packages:
        installed, version = check_package(package_name, import_name)
        status = "✓" if installed else "✗"
        if installed:
            print(f"{status} {package_name:20s} {version}")
        else:
            print(f"{status} {package_name:20s} NOT INSTALLED")
            all_ok = False
    
    print("\n" + "-" * 60)
    if all_ok:
        print("✓ All packages are installed correctly!")
        print("\nTo use this environment in Jupyter:")
        print("  1. Make sure you've activated the virtual environment")
        print("  2. Select 'Python (Sports Science)' as the kernel in your notebook")
        print("  3. If you don't see it, restart Jupyter Lab")
    else:
        print("✗ Some packages are missing!")
        print("\nTo install missing packages, run:")
        print("  source venv/bin/activate")
        print("  pip install -r requirements.txt")
    print("=" * 60)

if __name__ == "__main__":
    main()


