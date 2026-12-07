# Exercise 4: Mini text analyzer
print("\nExercise 4")
text = "AI helps people. Python helps AI students, and AI needs careful evaluation!"

clean_text = text.lower()
for punctuation in ".,!":
    clean_text = clean_text.replace(punctuation, "")

words = clean_text.split()
print("Words:", words)
frequencies = {}

for word in words:
    frequencies[word] = frequencies.get(word, 0) + 1

# Sort by descending frequency, then alphabetically for ties.
#top_three = sorted(
    #frequencies.items(),
    #key=lambda item: (-item[1], item[0])
#)[:3]

print("Frequency dictionary:", frequencies)
print("Total word count:", len(words))
print("Unique word count:", len(frequencies))
print('Frequency of "ai":', frequencies.get("ai", 0))
print("Three most frequent words:", top_three)

# Removing punctuation prevents "people." and "people" being different words.







# Optional challenge: Breadth-first search
def breadth_first_search(graph, start):
    queue = [start]
    visited = {start}
    order = []

    while queue:
        node = queue.pop(0)
        order.append(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


print("\nOptional challenge")
graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["D"],
    "D": [],
}
print("BFS order:", breadth_first_search(graph, "A"))

# The visited set prevents repeated visits and infinite loops in cyclic graphs.
graph["D"] = ["A"]
print("BFS with a cycle:", breadth_first_search(graph, "A"))