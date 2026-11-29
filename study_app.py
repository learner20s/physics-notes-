import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Physics Study Notes", page_icon="🔥", layout="centered")

st.sidebar.title("📚 My Physics Notes")
topic = st.sidebar.radio("Choose Topic:", ["Gradient of a Scalar", "My Saved Notes"])

if "custom_notes" not in st.session_state:
    st.session_state.custom_notes = []

if topic == "Gradient of a Scalar":
    st.title("🔥 Significance of Gradient of a Scalar")
    
    st.info("**Core Idea:** The gradient (∇φ) points in the direction where a scalar quantity increases fastest, always at **90°** to a constant-value surface.")

    with st.expander("📖 Key Takeaways & Analogies", expanded=True):
        st.markdown("""
        * **Constant Surface (Zero Change):** Walking along a ring of equal warmth around a campfire keeps temperature constant (change = 0).
        * **Why 90° Matters:** Stepping straight toward the fire at **90°** wastes zero movement sideways—100% of your step goes into hotter air.
        * **Bike Wheel Rule:** Even as you walk in a circle, a spoke always meets the tire at **90°**.
        * **Steepness, Not Speed:** Gradient measures change per **meter** (e.g., °C per meter), not per second.
        """)

    st.subheader("🎮 Interactive Campfire Simulation")
    st.write("Move the sliders to walk around the fire or step closer/farther:")

    col1, col2 = st.columns(2)
    with col1:
        angle_deg = st.slider("Walk Around Fire (Angle °)", 0, 360, 45)
    with col2:
        distance = st.slider("Distance from Fire (m)", 1.0, 4.0, 2.2, 0.1)

    theta = np.radians(angle_deg)
    x, y = distance * np.cos(theta), distance * np.sin(theta)
    
    temp = 100 / distance
    grad_mag = 100 / (distance ** 2)
    gx, gy = -np.cos(theta) * (grad_mag * 0.15), -np.sin(theta) * (grad_mag * 0.15)

    fig, ax = plt.subplots(figsize=(5, 5))
    circle_angles = np.linspace(0, 2 * np.pi, 200)
    
    for r in [1.0, 1.8, 2.6, 3.4]:
        ax.plot(r * np.cos(circle_angles), r * np.sin(circle_angles), '--', color='orange', alpha=0.4)
    
    ax.plot(distance * np.cos(circle_angles), distance * np.sin(circle_angles), '-', color='darkorange', linewidth=2, label="Constant Temp Ring")
    
    tx, ty = -np.sin(theta), np.cos(theta)
    ax.plot([x - tx, x + tx], [y - ty, y + ty], color='gray', linewidth=2, label="90° Tangent")

    ax.scatter(0, 0, color='red', s=250, label="Campfire 🔥", zorder=5)
    ax.scatter(x, y, color='blue', s=100, label="You", zorder=6)
    ax.quiver(x, y, gx, gy, angles='xy', scale_units='xy', scale=1, color='crimson', width=0.015, label="Gradient (∇T)")

    ax.set_xlim(-4.5, 4.5)
    ax.set_ylim(-4.5, 4.5)
    ax.set_aspect('equal')
    ax.legend(loc="upper right", fontsize=8)
    ax.set_title(f"Temp: {temp:.1f}°C | Gradient Steepness: {grad_mag:.1f} °C/m")
    st.pyplot(fig)

else:
    st.title("📝 Add & View Quick Notes")
    new_title = st.text_input("Topic Title")
    new_body = st.text_area("Write your note here...")
    if st.button("Save Note") and new_title and new_body:
        st.session_state.custom_notes.append((new_title, new_body))
        st.success("Note added!")
    
    for t, b in st.session_state.custom_notes:
        st.subheader(t)
        st.write(b)
        st.divider()
