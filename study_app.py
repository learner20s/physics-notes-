
import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="Physics Studio", page_icon="⚡", layout="wide")

# Custom vibrant dark-card styling
st.markdown("""
<style>
    .hero-box {
        background: linear-gradient(135deg, #ff512f 0%, #dd2476 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        margin-bottom: 20px;
    }
    .note-card {
        background-color: #1e2130;
        border-left: 5px solid #ff512f;
        padding: 15px;
        border-radius: 10px;
        margin-bottom: 12px;
        color: #f0f2f6;
    }
    .metric-pill {
        background-color: #262730;
        padding: 12px;
        border-radius: 10px;
        text-align: center;
        border: 1px solid #3d405b;
    }
</style>
""", unsafe_allow_html=True)

# Initialize saved notes
if "notes_db" not in st.session_state:
    st.session_state.notes_db = [
        {
            "chapter": "Vector Calculus",
            "title": "🔥 Campfire Analogy (Why 90° Matters)",
            "summary": "Walking in a circle around a fire keeps warmth constant (0 change). Turning 90° straight toward the fire wastes zero sideways motion—giving 100% maximum heat increase per step."
        },
        {
            "chapter": "Vector Calculus",
            "title": "🚲 Bike Wheel Rule",
            "summary": "Even as you walk around a curved ring, the gradient arrow rotates with the curve so the angle between the tangent (ring) and normal (gradient) stays locked at 90°."
        },
        {
            "chapter": "Vector Calculus",
            "title": "📏 Steepness vs. Speed",
            "summary": "Speed measures change over TIME (m/s). Gradient measures change over SPACE/DISTANCE (°C/m or V/m)."
        }
    ]

# Sidebar Navigation
st.sidebar.title("⚡ Physics Studio")
page = st.sidebar.radio("Navigate:", [
    "🔥 Animated Campfire Lab",
    "🏔️ 3D Hill & Contour Explorer",
    "📚 Organized Note Vault",
    "🧠 Quick Brain Check (Quiz)"
])

# ---------------------------------------------------------
# PAGE 1: ANIMATED CAMPFIRE LAB (WITH PLAY BUTTON!)
# ---------------------------------------------------------
if page == "🔥 Animated Campfire Lab":
    st.markdown("""
    <div class="hero-box">
        <h2>🔥 Gradient of a Scalar (∇φ) — Live Animation</h2>
        <p>Hit <b>▶ Play</b> below to watch a person orbit the campfire while the gradient arrow stays locked at <b>90°</b> to the constant-temperature ring!</p>
    </div>
    """, unsafe_allow_html=True)

    dist = st.slider("📏 Distance from Campfire (meters)", 1.0, 4.0, 2.2, 0.1)
    temp = 100 / dist
    steepness = 100 / (dist ** 2)

    c1, c2, c3 = st.columns(3)
    c1.metric("🌡️ Current Temp (Scalar)", f"{temp:.1f} °C")
    c2.metric("📈 Gradient Steepness |∇T|", f"{steepness:.1f} °C/m")
    c3.metric("📐 Angle to Ring", "90° Always")

    # Build smooth animation frames
    angles = np.linspace(0, 360, 37)
    circle_t = np.linspace(0, 2 * np.pi, 120)
    frames = []

    for deg in angles:
        rad = np.radians(deg)
        x, y = dist * np.cos(rad), dist * np.sin(rad)
        arrow_len = min(1.3, 0.35 + steepness * 0.012)
        gx, gy = -np.cos(rad) * arrow_len, -np.sin(rad) * arrow_len
        tx, ty = -np.sin(rad) * 1.1, np.cos(rad) * 1.1

        frames.append(go.Frame(
            data=[
                go.Scatter(x=[x - tx, x + tx], y=[y - ty, y + ty], mode="lines",
                           line=dict(color="#00f5d4", width=3, dash="dot"), name="90° Tangent"),
                go.Scatter(x=[x, x + gx], y=[y, y + gy], mode="lines+markers",
                           line=dict(color="#ff2a6d", width=5),
                           marker=dict(size=[8, 16], symbol=["circle", "triangle-up"], color="#ff2a6d"),
                           name="Gradient Arrow (∇T)"),
                go.Scatter(x=[x], y=[y], mode="markers+text", text=["🚶"], textposition="top center",
                           marker=dict(size=16, color="#05d9e8"), name="You")
            ],
            name=str(int(deg))
        ))

    rad0 = 0
    x0, y0 = dist, 0
    arrow_len0 = min(1.3, 0.35 + steepness * 0.012)

    fig = go.Figure(
        data=[
            # Index 0, 1, 2: Animated traces
            go.Scatter(x=[x0, x0], y=[-1.1, 1.1], mode="lines",
                       line=dict(color="#00f5d4", width=3, dash="dot"), name="90° Tangent"),
            go.Scatter(x=[x0, x0 - arrow_len0], y=[0, 0], mode="lines+markers",
                       line=dict(color="#ff2a6d", width=5),
                       marker=dict(size=[8, 16], color="#ff2a6d"), name="Gradient Arrow (∇T)"),
            go.Scatter(x=[x0], y=[0], mode="markers+text", text=["🚶"], textposition="top center",
                       marker=dict(size=16, color="#05d9e8"), name="You"),
            # Static background rings & fire
            go.Scatter(x=dist * np.cos(circle_t), y=dist * np.sin(circle_t), mode="lines",
                       line=dict(color="#ffbe0b", width=3), name="Constant Temp Ring"),
            go.Scatter(x=[0], y=[0], mode="markers+text", text=["🔥"], textfont=dict(size=28),
                       marker=dict(size=35, color="rgba(255,80,0,0.35)"), name="Campfire")
        ],
        frames=frames
    )

    fig.update_layout(
        template="plotly_dark",
        height=500,
        xaxis=dict(range=[-4.5, 4.5], zeroline=False, showgrid=True, gridcolor="#2b2d42"),
        yaxis=dict(range=[-4.5, 4.5], scaleanchor="x", zeroline=False, showgrid=True, gridcolor="#2b2d42"),
        updatemenus=[dict(
            type="buttons",
            showactive=False,
            y=1.12, x=0.05,
            buttons=[
                dict(label="▶ Play Orbit", method="animate",
                     args=[None, {"frame": {"duration": 70, "redraw": True}, "fromcurrent": True}]),
                dict(label="⏸ Pause", method="animate",
                     args=[[None], {"frame": {"duration": 0, "redraw": False}, "mode": "immediate"}])
            ]
        )],
        margin=dict(l=10, r=10, t=50, b=10)
    )
    st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------------
# PAGE 2: 3D HILL & CONTOUR EXPLORER
# ---------------------------------------------------------
elif page == "🏔️ 3D Hill & Contour Explorer":
    st.markdown("""
    <div class="hero-box">
        <h2>🏔️ 3D Elevation Hill = Scalar Field</h2>
        <p>Drag the 3D mountain with your finger! Flat rings around the hill are <b>constant elevation contours</b>; climbing straight up at <b>90°</b> is the gradient.</p>
    </div>
    """, unsafe_allow_html=True)

    gx = np.linspace(-3, 3, 50)
    gy = np.linspace(-3, 3, 50)
    X, Y = np.meshgrid(gx, gy)
    Z = 100 * np.exp(-(X**2 + Y**2) / 3.5)

    fig3d = go.Figure(data=[go.Surface(
        z=Z, x=X, y=Y, colorscale="Inferno",
        contours=dict(z=dict(show=True, usecolormap=True, highlightcolor="cyan", project_z=True))
    )])
    fig3d.update_layout(
        template="plotly_dark",
        height=520,
        scene=dict(xaxis_title="East-West (m)", yaxis_title="North-South (m)", zaxis_title="Height (m)"),
        margin=dict(l=0, r=0, t=20, b=0)
    )
    st.plotly_chart(fig3d, use_container_width=True)

# ---------------------------------------------------------
# PAGE 3: ORGANIZED NOTE VAULT
# ---------------------------------------------------------
elif page == "📚 Organized Note Vault":
    st.markdown("""
    <div class="hero-box">
        <h2>📚 My Organized Physics & Math Notes</h2>
        <p>Add new chapters, formulas, and visual takeaways anytime.</p>
    </div>
    """, unsafe_allow_html=True)

    with st.expander("➕ Add a New Study Note", expanded=False):
        chap = st.selectbox("Chapter", ["Vector Calculus", "Thermodynamics", "Electromagnetism", "Mechanics", "Other"])
        title = st.text_input("Note Heading (e.g., Divergence vs Gradient)")
        body = st.text_area("Write your simple explanation or analogy...")
        if st.button("💾 Save to Vault") and title and body:
            st.session_state.notes_db.append({"chapter": chap, "title": title, "summary": body})
            st.success("Saved to your Note Vault!")

    chapters = sorted(list(set(n["chapter"] for n in st.session_state.notes_db)))
    selected_chap = st.selectbox("Filter by Chapter:", ["All"] + chapters)

    for note in st.session_state.notes_db:
        if selected_chap == "All" or note["chapter"] == selected_chap:
            st.markdown(f"""
            <div class="note-card">
                <small style="color:#00f5d4;">📂 {note['chapter']}</small>
                <h4>{note['title']}</h4>
                <p>{note['summary']}</p>
            </div>
            """, unsafe_allow_html=True)

# ---------------------------------------------------------
# PAGE 4: QUICK QUIZ
# ---------------------------------------------------------
elif page == "🧠 Quick Brain Check (Quiz)":
    st.markdown("""
    <div class="hero-box">
        <h2>🧠 Quick Gradient Concept Check</h2>
        <p>Test your intuition with 2 quick questions!</p>
    </div>
    """, unsafe_allow_html=True)

    q1 = st.radio("1. If you walk along a constant-temperature ring around a fire, how much does temperature change?",
                  ["Increases rapidly", "Zero change (0°C)", "Decreases by half"])
    if st.button("Check Answer 1"):
        if q1 == "Zero change (0°C)":
            st.success("🎉 Spot on! A constant-value surface has zero change along it.")
        else:
            st.error("Not quite—because every point on that ring has the exact same temperature, change is 0!")

    st.divider()

    q2 = st.radio("2. Which angle off a constant surface gives the MAXIMUM increase per meter?",
                  ["0° (sideways)", "45° (diagonal)", "90° (normal/perpendicular)"])
    if st.button("Check Answer 2"):
        if q2 == "90° (normal/perpendicular)":
            st.success("🔥 Nailed it! 90° wastes zero movement sideways.")
        else:
            st.error("Try again! Any angle other than 90° wastes part of your step moving sideways.")
