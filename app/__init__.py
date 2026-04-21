import sys
import os

# Ensure the parent directory is in the python path so imports resolve correctly
root_dir = os.path.dirname(os.path.dirname(__file__))
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

from agent import root_agent
