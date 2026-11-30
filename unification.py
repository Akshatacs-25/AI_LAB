
# Unification in First Order Logic

def unify(x, y, substitution=None):
    if substitution is None:
        substitution = {}

    # If both expressions are identical
    if x == y:
        return substitution

    # If x is a variable
    if isinstance(x, str) and x.islower():
        return unify_variable(x, y, substitution)

    # If y is a variable
    if isinstance(y, str) and y.islower():
        return unify_variable(y, x, substitution)

    # If both are lists
    if isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y):
            return None

        for a, b in zip(x, y):
            substitution = unify(a, b, substitution)

            if substitution is None:
                return None

        return substitution

    # Expressions cannot be unified
    return None


def unify_variable(var, value, substitution):
    if var in substitution:
        return unify(substitution[var], value, substitution)

    if value in substitution:
        return unify(var, substitution[value], substitution)

    substitution[var] = value
    return substitution


# Example expressions
expr1 = ['Knows', 'x', 'John']
expr2 = ['Knows', 'Mary', 'y']

result = unify(expr1, expr2)

if result is not None:
    print("Unification successful")
    print("Substitution:", result)
else:
    print("Unification failed")
