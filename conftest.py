# conftest.py

import sys
import os

# Inserta src/ al inicio de sys.path
root = os.path.dirname(__file__)
src_path = os.path.join(root, "src")
sys.path.insert(0, src_path)
