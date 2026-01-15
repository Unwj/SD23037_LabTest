import streamlit as st
import numpy as np

POP_SIZE = 300
GENES_LEN = 80
GENERATIONS = 50
TARGET_ONES = 40 

def get_fitness(individual):
    
    count = np.sum(individual)
    return 80 - abs(count - TARGET_ONES)

st.title("Genetic Algorithm Bit Pattern Generator")

if st.button("Run Evolution"):
    pop = np.random.randint(2, size=(POP_SIZE, GENES_LEN))
    
    for gen in range(GENERATIONS):
        scores = np.array([get_fitness(ind) for ind in pop])
        best_idx = np.argmax(scores)
        
        pop = pop[np.argsort(scores)[-POP_SIZE:]]
        
    st.write(f"Final Generation: {GENERATIONS}")
    st.write(f"Best Fitness: {scores[best_idx]}")
    st.write("Best Bit Pattern:")
    st.write(pop[best_idx])