"""QuizGame class for managing quiz game sessions."""

import json
import os

from quiz import Quiz


class QuizGame:
    """Class for managing the overall quiz game."""

    STATE_FILE = "state.json"

    def __init__(self):
        """Initialize QuizGame and load state."""
        self.quizzes = []
        self.best_score = 0
        self.current_score = 0
        self.load_state()

    def add_quiz(self, question, choices, answer):
        """
        Add a quiz to the game.

        Args:
            question (str): Quiz question
            choices (list): List of answer choices
            answer (int): Index of correct answer
        """
        quiz = Quiz(question, choices, answer)
        self.quizzes.append(quiz)

    def start_game(self):
        """Start a new quiz game session."""
        if not self.quizzes:
            print("❌ No quizzes available!")
            return False

        self.current_score = 0
        print(f"\n{'=' * 50}")
        print("🎮 Welcome to Quiz Game!")
        print(f"{'=' * 50}")
        print(f"Total quizzes: {len(self.quizzes)}")
        print(f"Current best score: {self.best_score}/{len(self.quizzes)}")
        print(f"{'=' * 50}\n")

        for idx, quiz in enumerate(self.quizzes, 1):
            print(f"[Question {idx}/{len(self.quizzes)}]")
            quiz.display()

            while True:
                try:
                    user_answer = input(
                        f"Your answer (1-{len(quiz.choices)}): "
                    ).strip()
                    if not user_answer:
                        continue

                    choice_idx = int(user_answer) - 1
                    if choice_idx < 0 or choice_idx >= len(quiz.choices):
                        print(
                            "❌ Please enter a number between "
                            f"1 and {len(quiz.choices)}"
                        )
                        continue

                    break
                except ValueError:
                    print("❌ Invalid input! Please enter a number.")

            if quiz.is_correct(user_answer):
                print("✅ Correct!")
                self.current_score += 1
            else:
                print(
                    "❌ Wrong! The correct answer is: "
                    f"{quiz.get_answer_text()}"
                )

        self.end_game()
        return True

    def end_game(self):
        """End the game session and update best score."""
        print(f"\n{'=' * 50}")
        print("🏁 Game Over!")
        print(f"{'=' * 50}")
        print(f"Your score: {self.current_score}/{len(self.quizzes)}")

        if self.current_score > self.best_score:
            self.best_score = self.current_score
            print("🎉 New best score!")
        else:
            print(f"Best score: {self.best_score}/{len(self.quizzes)}")

        print(f"{'=' * 50}\n")
        self.save_state()

    def save_state(self):
        """Save game state to JSON file."""
        try:
            data = {
                "quizzes": [
                    {
                        "question": quiz.question,
                        "choices": quiz.choices,
                        "answer": quiz.answer,
                    }
                    for quiz in self.quizzes
                ],
                "best_score": self.best_score,
            }

            with open(self.STATE_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

            print(f"💾 Game state saved to {self.STATE_FILE}")
        except IOError as e:
            print(f"❌ Error saving state: {e}")

    def load_state(self):
        """Load game state from JSON file."""
        if not os.path.exists(self.STATE_FILE):
            return

        try:
            with open(self.STATE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)

            for quiz_data in data.get("quizzes", []):
                self.add_quiz(
                    quiz_data["question"],
                    quiz_data["choices"],
                    quiz_data["answer"],
                )

            self.best_score = data.get("best_score", 0)
            print(f"✅ Game state loaded from {self.STATE_FILE}")
        except (IOError, json.JSONDecodeError) as e:
            print(f"❌ Error loading state: {e}")

    def get_score(self):
        """Get the best score."""
        return self.best_score

    def get_quiz_count(self):
        """Get the number of quizzes."""
        return len(self.quizzes)


def get_performance_stats(game):
    """Get performance statistics for the game."""
    if game.get_quiz_count() == 0:
        return None

    return {
        "total_quizzes": game.get_quiz_count(),
        "best_score": game.get_score(),
        "best_percentage": (game.get_score() / game.get_quiz_count()) * 100,
    }
