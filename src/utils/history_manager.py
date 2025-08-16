# src/utils/history_manager.py

import json
import os

class HistoryManager:
    """
    Manages the saving and loading of calculation history to/from a JSON file.
    """
    def __init__(self, filename="calculation_history.json"):
        """
        Initializes the HistoryManager.
        Args:
            filename (str): The name of the JSON file to store history.
        """
        self.filename = filename
        self.history = self._load_history()

    def _load_history(self):
        """
        Loads the calculation history from the JSON file.
        Returns:
            list: A list of dictionaries representing past calculations.
        """
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                # Handle corrupted JSON file
                print(f"Warning: Could not decode JSON from {self.filename}. Starting with empty history.")
                return []
            except Exception as e:
                print(f"Error loading history from {self.filename}: {e}. Starting with empty history.")
                return []
        return []

    def _save_history(self):
        """
        Saves the current calculation history to the JSON file.
        """
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(self.history, f, indent=4)
        except Exception as e:
            print(f"Error saving history to {self.filename}: {e}")

    def add_calculation(self, calculation_data):
        """
        Adds a new calculation to the history.
        Args:
            calculation_data (dict): A dictionary containing details of the calculation.
                                     Expected keys: 'operation', 'expression', 'variable',
                                     'result_latex', 'result_preview', 'steps',
                                     and optionally 'limit_point', 'limit_direction'.
        """
        # Add a timestamp for better history management (optional)
        # from datetime import datetime
        # calculation_data['timestamp'] = datetime.now().isoformat()

        self.history.append(calculation_data)
        # Keep history to a reasonable size (e.g., last 50 calculations)
        self.history = self.history[-50:]
        self._save_history()

    def get_history(self):
        """
        Retrieves the entire calculation history.
        Returns:
            list: A list of dictionaries representing past calculations.
        """
        return self.history

    def clear_history(self):
        """
        Clears all calculation history.
        """
        self.history = []
        self._save_history()

