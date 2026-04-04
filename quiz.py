"""Quiz class for the Quiz Game."""


class Quiz:
    """Class representing a single quiz question."""

    def __init__(self, question, choices, answer):
        """
        Initialize a Quiz object.

        Args:
            question (str): The quiz question
            choices (list): List of answer choices
            answer (int): Index of correct answer (0-based)
        """
        self.question = question.strip()
        self.choices = [choice.strip() for choice in choices]
        self.answer = answer

    def is_correct(self, user_answer):
        """
        Check if user's answer is correct.

        Args:
            user_answer (str): User's answer input

        Returns:
            bool: True if correct, False otherwise
        """
        user_answer = user_answer.strip()

        try:
            user_idx = int(user_answer) - 1  # Convert 1-based to 0-based index
            if user_idx < 0 or user_idx >= len(self.choices):
                return False
            return user_idx == self.answer
        except (ValueError, IndexError):
            return False

    def display(self):
        """Display the quiz question and choices."""
        print(f"\n{self.question}")
        for i, choice in enumerate(self.choices, 1):
            print(f"{i}. {choice}")

    def get_answer_text(self):
        """Get the text of the correct answer."""
        return self.choices[self.answer]
