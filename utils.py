"""Utility functions for the Quiz Game."""

import os
import platform


def clear_screen():
    """Clear the console screen."""
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")


def get_user_input(prompt, valid_options=None):
    """
    Get user input with optional validation.

    Args:
        prompt (str): The input prompt
        valid_options (list): List of valid options to validate against

    Returns:
        str: User input
    """
    while True:
        user_input = input(prompt).strip()

        if not user_input:
            print("❌ Input cannot be empty!")
            continue

        if valid_options and user_input not in valid_options:
            print(
                f"❌ Invalid input! Valid options: {', '.join(valid_options)}"
            )
            continue

        return user_input


def format_score(current, total):
    """
    Format and display a score.

    Args:
        current (int): Current score
        total (int): Total possible score

    Returns:
        str: Formatted score string
    """
    percentage = (current / total * 100) if total > 0 else 0
    return f"{current}/{total} ({percentage:.1f}%)"


def get_grade(score, total):
    """
    Get letter grade based on score percentage.

    Args:
        score (int): Current score
        total (int): Total possible score

    Returns:
        str: Letter grade (A, B, C, D, F)
    """
    if total == 0:
        return "N/A"

    percentage = (score / total) * 100

    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"
