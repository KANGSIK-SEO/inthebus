"""Main entry point for the Quiz Game."""

from quiz_game import QuizGame


def initialize_sample_quizzes(game):
    """Initialize the game with sample quizzes."""
    # Quiz 1: Daily Life / Stock Market Quiz
    game.add_quiz(
        "아래 숫자가 의미하는 것은 무엇입니까?",
        ["4번", "5번", "6번", "7번"],
        2,  # Answer: 6번 (index 2)
    )

    # Quiz 2: Korean Stock Market Quiz
    game.add_quiz(
        "한국 기업의 오늘 거래 흐름 정보는 어디서 확인할 수 있습니까?",
        ["한국거래소", "대한민국", "한국신문", "한국신문사"],
        0,  # Answer: 한국거래소 (index 0)
    )

    # Quiz 3: Technology Quiz
    game.add_quiz(
        "표준화된 전자 문서 형식(8글자)은 무엇입니까?",
        ["Python", "JavaScript", "XML", "API"],
        2,  # Answer: XML (index 2)
    )

    # Quiz 4: Programming Quiz
    game.add_quiz(
        "Python에서 데이터를 저장하는 가장 기본적인 자료 구조는?",
        ["List", "String", "Integer", "Boolean"],
        0,  # Answer: List (index 0)
    )

    # Quiz 5: General Knowledge Quiz
    game.add_quiz(
        "다음 중 Git의 기본 명령어가 아닌 것은?",
        ["commit", "push", "merge", "delete"],
        3,  # Answer: delete (index 3)
    )

    # Quiz 6: Web Technology Quiz
    game.add_quiz(
        "JSON 파일의 기본 인코딩은?",
        ["ASCII", "UTF-8", "UTF-16", "ISO-8859-1"],
        1,  # Answer: UTF-8 (index 1)
    )

    # Quiz 7: Data Structure Quiz
    game.add_quiz(
        "다음 중 O(1) 시간 복잡도를 가지는 것은?",
        ["배열 접근", "삽입 정렬", "병합 정렬", "이진 탐색"],
        0,  # Answer: 배열 접근 (index 0)
    )

    # Quiz 8: Computer Science Quiz
    game.add_quiz(
        "컴퓨터의 중앙 처리 장치를 나타내는 약자는?",
        ["GPU", "CPU", "RAM", "SSD"],
        1,  # Answer: CPU (index 1)
    )

    # Quiz 9: Database Quiz
    game.add_quiz(
        "관계형 데이터베이스에서 테이블의 행(row)을 의미하는 용어는?",
        ["칼럼", "필드", "레코드", "키"],
        2,  # Answer: 레코드 (index 2)
    )

    # Quiz 10: Software Development Quiz
    game.add_quiz(
        "버전 관리 시스템 Git을 만든 사람은?",
        [
            "린우스 토발즈",
            "리누스 토르발즈",
            "라이너스 토르발드",
            "라이너스 토발즈",
        ],
        1,  # Answer: 리누스 토르발즈 (index 1)
    )


def main():
    """Main function to run the Quiz Game."""
    game = QuizGame()

    # If no quizzes are loaded from state, initialize with samples
    if game.get_quiz_count() == 0:
        print("📚 Initializing quizzes...")
        initialize_sample_quizzes(game)
        game.save_state()

    while True:
        print("\n" + "=" * 50)
        print("🎮 Quiz Game Menu")
        print("=" * 50)
        print("1. Start Quiz Game")
        print("2. View Best Score")
        print("3. View All Quizzes")
        print("4. Exit")
        print("=" * 50)

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            game.start_game()
        elif choice == "2":
            print(
                f"\n🏆 Best Score: {game.get_score()}/{game.get_quiz_count()}"
            )
        elif choice == "3":
            print(f"\n📋 Total Quizzes: {game.get_quiz_count()}")
            for i, quiz in enumerate(game.quizzes, 1):
                print(f"{i}. {quiz.question}")
        elif choice == "4":
            print("\n👋 Thank you for playing!")
            break
        else:
            print("\n❌ Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
