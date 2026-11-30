
from itertools import product

# Knowledge Base
# P = It is raining
# Q = The road is wet
# R = The road is slippery

def knowledge_base(P, Q, R):
    return (P and (P implies Q)) if False else (
        P and ((not P) or Q) and (Q or R)
    )

# Check entailment
def entails(query):
    symbols = ['P', 'Q', 'R']

    for values in product([True, False], repeat=3):
        model = dict(zip(symbols, values))

        P = model['P']
        Q = model['Q']
        R = model['R']

        # KB: P, P -> Q, Q -> R
        KB = P and ((not P) or Q) and ((not Q) or R)

        # Query: R
        if KB and not query(model):
            return False

    return True

# Query
query = lambda model: model['R']

if entails(query):
    print("Query is entailed by the Knowledge Base")
else:
    print("Query is NOT entailed by the Knowledge Base")
