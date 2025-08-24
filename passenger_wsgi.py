import os
import sys

# Add the application's directory to the Python path
sys.path.insert(0, os.path.dirname(__file__))

# Import the Flask app instance from your main file (app.py)
# The variable MUST be named 'application' for Passenger to find it.
from app import app as application  # noqa: F401
