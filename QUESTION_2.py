import streamlit as st

def evaluate_ac_rules(facts):
    if facts['windows_open'] == True:
        return {"Mode": "OFF", "Fan": "LOW", "Setpoint": "-", "Reason": "Windows are open"}
    
    if facts['occupancy'] == "EMPTY":
        return {"Mode": "ECO", "Fan": "LOW", "Setpoint": "27°C", "Reason": "Home empty; save energy"}
 
    if facts['temperature'] <= 22:
        return {"Mode": "OFF", "Fan": "LOW", "Setpoint": "-", "Reason": "Already cold"}

    if facts['occupancy'] == "OCCUPIED" and facts['temperature'] > 30 and facts['humidity'] >= 70:
        return {"Mode": "COOL", "Fan": "HIGH", "Setpoint": "23°C", "Reason": "Hot and humid"}

    if facts['occupancy'] == "OCCUPIED" and facts['time_of_day'] == "NIGHT" and facts['temperature'] >= 26:
        return {"Mode": "SLEEP", "Fan": "LOW", "Setpoint": "26°C", "Reason": "Night comfort"}

    if facts['occupancy'] == "OCCUPIED" and facts['temperature'] >= 28:
        return {"Mode": "COOL", "Fan": "MEDIUM", "Setpoint": "24°C", "Reason": "Temperature high"}

    return {"Mode": "IDLE", "Fan": "LOW", "Setpoint": "-", "Reason": "No specific rule met"}

st.title("AC Controller Rule-Based System")

test_facts = {
    "temperature": 22,
    "humidity": 46,
    "occupancy": "OCCUPIED",
    "time_of_day": "NIGHT",
    "windows_open": False
}

if st.button("Evaluate Home Condition"):
    result = evaluate_ac_rules(test_facts)
    st.write("### Current Facts", test_facts)
    st.write("### Decision Result")
    st.table([result])