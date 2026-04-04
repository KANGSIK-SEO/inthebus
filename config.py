"""Configuration settings for the Quiz Game."""

# Game settings
GAME_TITLE = "🎮 Quiz Game - Python 첫 발자국"
MAX_CHOICES = 4
MIN_QUESTIONS = 1
DEFAULT_STATE_FILE = "state.json"

# Display settings
SEPARATOR = "=" * 50
EMOJI_SUCCESS = "✅"
EMOJI_ERROR = "❌"
EMOJI_TROPHY = "🏆"
EMOJI_MENU = "🎮"
EMOJI_DOCUMENT = "📋"
EMOJI_BOOKS = "📚"
EMOJI_SAVE = "💾"
EMOJI_GOODBYE = "👋"
EMOJI_FIRE = "🎉"
EMOJI_FINISH = "🏁"

# Colors (for future enhancement)
COLOR_GREEN = "\033[92m"
COLOR_RED = "\033[91m"
COLOR_YELLOW = "\033[93m"
COLOR_RESET = "\033[0m"


def get_menu_text():
    """Get the main menu text."""
    return f"""
{SEPARATOR}
{EMOJI_MENU} Quiz Game Menu
{SEPARATOR}
1. Start Quiz Game
2. View Best Score
3. View All Quizzes
4. Exit
{SEPARATOR}
"""


def get_welcome_text(total_quizzes, best_score):
    """Get the welcome text for game start."""
    return f"""
{SEPARATOR}
{EMOJI_MENU} Welcome to Quiz Game!
{SEPARATOR}
Total quizzes: {total_quizzes}
Current best score: {best_score}/{total_quizzes}
{SEPARATOR}
"""


def get_game_over_text():
    """Get the game over text."""
    return f"\n{SEPARATOR}\n{EMOJI_FINISH} Game Over!\n{SEPARATOR}"
