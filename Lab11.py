import os
import matplotlib.pyplot as plt


def load_students():
    students = {}

    with open("data/students.txt", "r") as file:
        for line in file:
            line = line.strip()

            if line:
                student_id = line[:3]
                student_name = line[3:]
                students[student_name] = student_id

    return students


def load_assignments():
    assignments = {}

    with open("data/assignments.txt", "r") as file:
        lines = [line.strip() for line in file if line.strip()]

    
    for i in range(0, len(lines), 3):
        name = lines[i]
        assignment_id = lines[i + 1]
        points = int(lines[i + 2])

        assignments[name] = {
            "id": assignment_id,
            "points": points
        }

    return assignments


def load_submissions():
    submissions = []

   
    for filename in os.listdir("data/submissions"):
        if filename.endswith(".txt"):
            path = os.path.join("data/submissions", filename)

            with open(path, "r") as file:
                for line in file:
                    line = line.strip()

                    if line:
                        student_id, assignment_id, percent = line.split("|")

                        submissions.append({
                            "student_id": student_id,
                            "assignment_id": assignment_id,
                            "percent": float(percent)
                        })

    return submissions


def student_grade(student_name, students, assignments, submissions):
    if student_name not in students:
        print("Student not found")
        return

    student_id = students[student_name]
    total_points_earned = 0

    for submission in submissions:
        if submission["student_id"] == student_id:
            for assignment in assignments.values():
                if submission["assignment_id"] == assignment["id"]:
                    points_earned = (
                        submission["percent"] / 100
                    ) * assignment["points"]

                    total_points_earned += points_earned
                    break

    grade = round((total_points_earned / 1000) * 100)
    print(str(grade) + "%")


def assignment_statistics(assignment_name, assignments, submissions):
    if assignment_name not in assignments:
        print("Assignment not found")
        return

    assignment_id = assignments[assignment_name]["id"]
    scores = []

    for submission in submissions:
        if submission["assignment_id"] == assignment_id:
            scores.append(submission["percent"])

    minimum = round(min(scores))
    average = int(sum(scores) / len(scores))
    maximum = round(max(scores))

    print("Min: " + str(minimum) + "%")
    print("Avg: " + str(average) + "%")
    print("Max: " + str(maximum) + "%")


def assignment_graph(assignment_name, assignments, submissions):
    if assignment_name not in assignments:
        print("Assignment not found")
        return

    assignment_id = assignments[assignment_name]["id"]
    scores = []

    for submission in submissions:
        if submission["assignment_id"] == assignment_id:
            scores.append(submission["percent"])

    plt.hist(scores, bins=[0, 20, 40, 60, 80, 100])
    plt.title(assignment_name + " Scores")
    plt.xlabel("Percent Score")
    plt.ylabel("Number of Students")
    plt.show()


def main():
    students = load_students()
    assignments = load_assignments()
    submissions = load_submissions()

    print("1. Student grade")
    print("2. Assignment statistics")
    print("3. Assignment graph")
    print()

    selection = input("Enter your selection: ")

    if selection == "1":
        name = input("What is the student's name: ")
        student_grade(name, students, assignments, submissions)

    elif selection == "2":
        name = input("What is the assignment name: ")
        assignment_statistics(name, assignments, submissions)

    elif selection == "3":
        name = input("What is the assignment name: ")
        assignment_graph(name, assignments, submissions)


if __name__ == "__main__":
    main()

