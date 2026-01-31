import streamlit as st
import numpy as np
import pandas as pd

def simulate_pid(kp, ki, kd, setpoint, system_tau=0.1, steps=200):
    """
    Simulates a PID controller on a simple first-order system.
    
    Args:
        kp, ki, kd (float): PID gains
        setpoint (float): The target value for the system
        system_tau (float): Time constant of the system (simulates lag/inertia)
        steps (int): Number of simulation time steps
    """
    
    # Initialize simulation variables
    time = np.arange(steps)
    pv = np.zeros(steps)       # Process Variable
    error = np.zeros(steps)
    integral = np.zeros(steps)
    derivative = np.zeros(steps)
    output = np.zeros(steps)
    
    # Individual term contributions
    p_term = np.zeros(steps)
    i_term = np.zeros(steps)
    d_term = np.zeros(steps)
    
    # Initial state
    pv[0] = 0.0
    last_error = 0.0
    
    # Simulation loop
    for t in range(1, steps):
        # Calculate PID error
        error[t] = setpoint - pv[t-1]
        
        # Proportional term
        p_term[t] = kp * error[t]
        
        # Integral term (with accumulation)
        integral[t] = integral[t-1] + error[t]
        i_term[t] = ki * integral[t]
        
        # Derivative term
        derivative[t] = error[t] - last_error
        d_term[t] = kd * derivative[t]
        
        # Combine terms for PID output
        output[t] = p_term[t] + i_term[t] + d_term[t]
        
        # Update system (simulated process)
        # This is a simple first-order system:
        # PV new = PV old + (change driven by PID output)
        pv[t] = pv[t-1] + (output[t] - pv[t-1]) * system_tau
        
        # Store last error for next derivative calculation
        last_error = error[t]

    # Create a DataFrame for easy plotting
    data = pd.DataFrame({
        'Time': time,
        'Setpoint': setpoint,
        'Process Variable': pv,
        'P Term': p_term,
        'I Term': i_term,
        'D Term': d_term,
        'PID Output': output
    })
    
    return data

# --- Streamlit App ---

st.set_page_config(layout="wide")
st.title("Interactive PID Controller Simulation")

# --- Sidebar for Controls ---
st.sidebar.header("PID Gains")
kp = st.sidebar.slider("Kp (Proportional)", 0.0, 5.0, 1.2, 0.1)
ki = st.sidebar.slider("Ki (Integral)", 0.0, 1.0, 0.1, 0.01)
kd = st.sidebar.slider("Kd (Derivative)", 0.0, 2.0, 0.05, 0.01)

st.sidebar.header("Simulation Settings")
setpoint = st.sidebar.slider("Setpoint (SP)", 0.0, 100.0, 50.0, 1.0)
system_tau = st.sidebar.slider("System Lag (Tau)", 0.01, 1.0, 0.2, 0.01)
sim_steps = st.sidebar.slider("Simulation Steps", 100, 1000, 250, 10)

st.sidebar.header("Graph Toggles")
show_sp = st.sidebar.checkbox("Show Setpoint", True)
show_pv = st.sidebar.checkbox("Show Process Variable", True)
show_p = st.sidebar.checkbox("Show P Term", False)
show_i = st.sidebar.checkbox("Show I Term", False)
show_d = st.sidebar.checkbox("Show D Term", False)
show_output = st.sidebar.checkbox("Show PID Output", False)

# --- Main Page ---

# Run the simulation
sim_data = simulate_pid(kp, ki, kd, setpoint, system_tau, sim_steps)

# Get the last values for display
last_values = sim_data.iloc[-1]

# Display current values as metrics
st.subheader("Final State Values")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Process Variable", f"{last_values['Process Variable']:.2f}")
col2.metric("P Term", f"{last_values['P Term']:.2f}")
col3.metric("I Term", f"{last_values['I Term']:.2f}")
col4.metric("D Term", f"{last_values['D Term']:.2f}")

# --- Plotting ---
st.subheader("PID Simulation Graph")

# Create a list of columns to plot based on toggles
plot_data = sim_data.set_index('Time')
columns_to_plot = []
if show_sp:
    columns_to_plot.append('Setpoint')
if show_pv:
    columns_to_plot.append('Process Variable')
if show_p:
    columns_to_plot.append('P Term')
if show_i:
    columns_to_plot.append('I Term')
if show_d:
    columns_to_plot.append('D Term')
if show_output:
    columns_to_plot.append('PID Output')

# Plot the selected data
if columns_to_plot:
    st.line_chart(plot_data[columns_to_plot])
else:
    st.warning("Please select at least one series to display.")

st.markdown("---")
st.subheader("Raw Simulation Data")
st.dataframe(sim_data.tail(15))