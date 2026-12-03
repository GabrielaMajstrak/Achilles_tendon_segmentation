"""Dodaje src/ do sys.path, żeby skrypty działały bez instalacji pakietu."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
