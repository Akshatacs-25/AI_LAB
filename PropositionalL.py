
from itertools import product

# Step 1: Define the knowledge base
# Example propositions: P, Q, R

knowledge_base = [
    "P",           # Fact: P is true
    "P -> Q",      # If P, then Q
    "Q -> R"       # If Q, then R
]

# Step 2: Define the query
query = "R"


# Step 3: Evaluate logical expressions
def evaluate(expr, values):

    expr = expr.strip()

    if expr.startswith("NOT "):
        return not evaluate(expr[4:], values)

    if " -> " in expr:
        p, q = expr.split(" -> ")
        return (not evaluate(p, values)) or evaluate(q, values)

    if " AND " in expr:
        p, q = expr.split(" AND ")
        return evaluate(p, values) and evaluate(q, values)

    if " OR " in expr:
        p, q = expr.split(" OR ")
        return evaluate(p, values) or evaluate(q, values)

    if expr in values:
        return values[expr]

    raise ValueError("Invalid expression: " + expr)


# Step 4: Find all propositions
symbols = sorted(set(
    symbol
    for sentence in knowledge_base + [query]
    for symbol in sentence.replace("->", " ")
                          .replace("AND", " ")
                          .replace("OR", " ")
                          .replace("NOT", " ").split()
))

# Step 5: Generate truth table
entails = True

print("Truth Table")
print("Symbols:", symbols)

for combination in product([False, True], repeat=len(symbols)):

    values = dict(zip(symbols, combination))

    kb_true = all(
        evaluate(sentence, values)
        for sentence in knowledge_base
    )

    query_true = evaluate(query, values)

    print(values, "KB:", kb_true, "Query:", query_true)

    # If KB is true but query is false,
    # entailment does not hold.
    if kb_true and not query_true:
        entails = False


# Step 6: Display result
print("\nKnowledge Base:")
print(knowledge_base)

print("Query:", query)

if entails:
    print("Result: KB entails the Query (KB |= Query)")
else:
    print("Result: KB does NOT entail the Query")
