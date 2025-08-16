import random

QUESTIONS = [
    ("sin(π + x)", "-sin(x)"),
    ("sin(π - x)", "sin(x)"),
    ("sin(2π - x)", "-sin(x)"),
    ("sin(π/2 + x)", "cos(x)"),
    ("sin(π/2 - x)", "cos(x)"),
    ("sin(3π/2 + x)", "-cos(x)"),
    ("sin(3π/2 - x)", "-cos(x)"),
    ("cos(π + x)", "-cos(x)"),
    ("cos(π - x)", "-cos(x)"),
    ("cos(2π - x)", "cos(x)"),
    ("cos(π/2 + x)", "-sin(x)"),
    ("cos(π/2 - x)", "sin(x)"),
    ("cos(3π/2 + x)", "sin(x)"),
    ("cos(3π/2 - x)", "-sin(x)"),
    ("tan(π + x)", "tan(x)"),
    ("tan(π - x)", "-tan(x)"),
    ("tan(π/2 + x)", "-cot(x)"),
    ("tan(π/2 - x)", "cot(x)"),
    ("tan(3π/2 + x)", "-cot(x)"),
    ("tan(3π/2 - x)", "cot(x)"),
]


def main() -> None:
    """Run an interactive trig identity practice session."""
    print("三角函数诱导公式练习。输入化简后的函数，如 -sin(x)。输入 q 退出。")
    correct = 0
    total = 0
    while True:
        question, answer = random.choice(QUESTIONS)
        user = input(f"化简 {question} = ")
        if user.lower() == "q":
            break
        total += 1
        normalized = user.replace(" ", "").lower()
        if normalized == answer:
            print("正确！")
            correct += 1
        else:
            print(f"错误。正确答案是 {answer}")
    print(f"练习结束。正确 {correct}/{total} 题。")


if __name__ == "__main__":
    main()
