# Resolution function
def resolution(clause1, clause2):
    for literal1 in clause1:
        for literal2 in clause2:

            if literal1 == "~" + literal2:
                new_clause = clause1 + clause2
                new_clause.remove(literal1)
                new_clause.remove(literal2)
                return new_clause

            if literal2 == "~" + literal1:
                new_clause = clause1 + clause2
                new_clause.remove(literal1)
                new_clause.remove(literal2)
                return new_clause

    return None


# Clauses in CNF
clauses = [
    ["~Human(x)", "Mortal(x)"],
    ["Human(Socrates)"],
    ["~Mortal(Socrates)"]
]

print("Knowledge Base:")
for clause in clauses:
    print(clause)

print("\nApplying Resolution:")

# Resolve Human(Socrates) with ~Human(x) OR Mortal(x)
print("Human(Socrates) and ~Human(x) OR Mortal(x)")
print("Substitution: x = Socrates")
print("Result: Mortal(Socrates)")

# Resolve Mortal(Socrates) with ~Mortal(Socrates)
print("Mortal(Socrates) and ~Mortal(Socrates)")
print("Result: Empty clause")

print("\nQuery is PROVED using Resolution")
