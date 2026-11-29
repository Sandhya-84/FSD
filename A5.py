students = []

def get_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\n--- Student {i + 1} ---")
    name = input("Name: ").strip()
    marks = list(map(float, input("Enter marks separated by space (e.g. 85 90 78): ").split()))
    
    total = sum(marks)
    avg = total / len(marks)
    grade = get_grade(avg)
    
    students.append({
        "name": name,
        "marks": marks,
        "total": total,
        "average": avg,
        "grade": grade
    })

print("\n" + "=" * 45)
print("STUDENT MARKS REPORT")
print("=" * 45)

for s in students:
    print(f"{s['name']:<15} | Avg: {s['average']:6.2f} | Grade: {s['grade']}")

class_avg = sum(s["average"] for s in students) / len(students)
topper = max(students, key=lambda s: s["average"])

grade_dist = {}
for s in students:
    g = s["grade"]
    grade_dist[g] = grade_dist.get(g, 0) + 1

print("-" * 45)
print(f"Class Average : {class_avg:.2f}")
print(f"Topper        : {topper['name']} ({topper['average']:.2f}%)")
print("Grade Counts  :", grade_dist)
print("=" * 45)