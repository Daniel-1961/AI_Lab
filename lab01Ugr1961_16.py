# Name: Daniel Dawit
# Student ID: UGR/1961/16


# Exercise 1: Grade analyzer
def analyze_scores(scores, pass_mark=50):
    return {
        "count": len(scores),
        "mean": sum(scores) / len(scores) if scores else None,
        "maximum": max(scores) if scores else None,
        "minimum": min(scores) if scores else None,
        "passing_scores": [s for s in scores if s >= pass_mark],
    }


print("\nExercise 1")
scores = [48, 76, 91, 65, 39, 84]
print("Pass mark 50:", analyze_scores(scores))
print("Pass mark 70:", analyze_scores(scores, 70))
print("Empty list:", analyze_scores([]))



# Exercise 2: Student record processing
def passing_students(records, threshold):
    return [
        student["name"]
        for student in records
        if student["score"] >= threshold
    ]


def display_students(records, threshold):
    for student in records:
        status = "Pass" if student["score"] >= threshold else "Fail"
        print(f"{student['name']}: {status}")


print("\nExercise 2")
students = [
    {"name": "Abebe", "department": "Information Systems", "score": 82},
    {"name": "Daniel", "department": "Computer Science", "score": 47},
    {"name": "Aman", "department": "Software Engineering", "score": 90},
    {"name": "Almaz", "department": "Information Technology", "score": 50},
]

print("Passing students:", passing_students(students, 50))
display_students(students, 50)

students.append(
    {"name": "Abel", "department": "Information Systems", "score": 68}
)

print("\nAfter adding a student:")
print("Passing students:", passing_students(students, 50))
display_students(students, 50)

print("Optional email:", students[0].get("email", "Not provided"))


# Exercise 3: Rule-based traffic agent
def traffic_agent(light, pedestrian_waiting):
    if light == "red":
        return "stop"
    elif light == "yellow":
        return "slow_down"
    elif light == "green":
        if pedestrian_waiting:
            return "yield"
        return "go"
    else:
        return "invalid_signal"


print("\nExercise 3")
test_cases = [
    ("red", False),
    ("yellow", True),
    ("green", True),
    ("green", False),
    ("blue", False),
]

for light, pedestrian_waiting in test_cases:
    action = traffic_agent(light, pedestrian_waiting)
    print(f"{light}, pedestrian waiting={pedestrian_waiting} -- {action}")



print("\nExercise 4")
text = "AI helps people. Python helps AI students, and AI needs careful evaluation!"

clean_text = text.lower()
for punctuation in ".,!":
    clean_text = clean_text.replace(punctuation, "")

words = clean_text.split()
#print("Words:", words)

frequencies = {}

for word in words:
    frequencies[word] = frequencies.get(word, 0) + 1

top_three = sorted(
    frequencies.items(),
    key=lambda item: (-item[1], item[0])
)[:3]

print("Frequency dictionary:", frequencies)
print("Total word:", len(words))
print("Unique word:", len(frequencies))
print('Frequency of "ai":', frequencies.get("ai", 0))
print("Three most frequent words:", top_three)


