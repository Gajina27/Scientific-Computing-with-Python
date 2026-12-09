
def arithmetic_arranger(problems, show_answers=False):
    if len(problems) > 5:
        return "Error: Too many problems."

    top_line = []
    bottom_line = []
    dash_line = []
    answer_line = []

    for problem in problems:
        first, operator, second = problem.split()

        if operator not in ("+", "-"):
            return "Error: Operator must be '+' or '-'."

        if not first.isdigit() or not second.isdigit():
            return "Error: Numbers must only contain digits."

        if len(first) > 4 or len(second) > 4:
            return "Error: Numbers cannot be more than four digits."

        width = max(len(first), len(second)) + 2

        top_line.append(first.rjust(width))
        bottom_line.append(operator + " " + second.rjust(width - 2))
        dash_line.append("-" * width)

        if show_answers:
            if operator == "+":
                answer = int(first) + int(second)
            else:
                answer = int(first) - int(second)

            answer_line.append(str(answer).rjust(width))

    arranged = (
        "    ".join(top_line)
        + "\n"
        + "    ".join(bottom_line)
        + "\n"
        + "    ".join(dash_line)
    )

    if show_answers:
        arranged += "\n" + "    ".join(answer_line)

    return arranged


print(f'\n{arithmetic_arranger(["32 + 698", "3801 - 2", "45 + 43", "123 + 49"])}')
