
# First Order Logic Resolution

# Step 1: Knowledge Base in CNF
# Each clause is represented as a list of literals.
# A literal is (predicate, arguments, negated)

knowledge_base = [
    # Human(x) -> Mortal(x)
    [("Human", ["x"], True),
     ("Mortal", ["x"], False)],

    # Human(Socrates)
    [("Human", ["Socrates"], False)]
]

# Step 2: Query
query = ("Mortal", ["Socrates"], False)


# Step 3: Check whether a term is a variable
def is_variable(term):
    return term[0].islower()


# Step 4: Apply substitution
def substitute(term, substitution):
    while term in substitution:
        term = substitution[term]
    return term


# Step 5: Unification algorithm
def unify(args1, args2):
    substitution = {}

    for a, b in zip(args1, args2):
        a = substitute(a, substitution)
        b = substitute(b, substitution)

        if a == b:
            continue

        if is_variable(a):
            substitution[a] = b
        elif is_variable(b):
            substitution[b] = a
        else:
            return None

    return substitution


# Step 6: Apply substitution to literal
def apply_substitution(literal, substitution):
    predicate, args, negated = literal

    new_args = [
        substitute(arg, substitution)
        for arg in args
    ]

    return (predicate, new_args, negated)


# Step 7: Resolution
def resolve(clause1, clause2):

    resolvents = []

    for lit1 in clause1:
        for lit2 in clause2:

            pred1, args1, neg1 = lit1
            pred2, args2, neg2 = lit2

            # Predicates must match
            # Signs must be opposite
            if pred1 == pred2 and neg1 != neg2:

                substitution = unify(args1, args2)

                if substitution is not None:

                    new_clause = []

                    for lit in clause1:
                        if lit != lit1:
                            new_clause.append(
                                apply_substitution(
                                    lit, substitution
                                )
                            )

                    for lit in clause2:
                        if lit != lit2:
                            new_clause.append(
                                apply_substitution(
                                    lit, substitution
                                )
                            )

                    resolvents.append(new_clause)

    return resolvents


# Step 8: Negate query and add to KB
negated_query = (
    query[0],
    query[1],
    not query[2]
)

clauses = knowledge_base + [[negated_query]]


# Step 9: Resolution proof
def resolution(clauses):

    print("\nInitial Clauses:")
    for clause in clauses:
        print(clause)

    while True:

        new_clauses = []

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):

                resolvents = resolve(
                    clauses[i], clauses[j]
                )

                for resolvent in resolvents:

                    print("\nResolvent:", resolvent)

                    # Empty clause means contradiction
                    if len(resolvent) == 0:
                        return True

                    if resolvent not in clauses:
                        new_clauses.append(resolvent)

        if not new_clauses:
            return False

        clauses.extend(new_clauses)


# Step 10: Display result
print("Knowledge Base:")
print("1. All humans are mortal")
print("2. Socrates is a human")

print("\nQuery: Mortal(Socrates)")

result = resolution(clauses)

if result:
    print("\nEmpty clause derived!")
    print("Query is PROVED.")
    print("KB |= Mortal(Socrates)")
else:
    print("\nQuery cannot be proved by resolution.")
