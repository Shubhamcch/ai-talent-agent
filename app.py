import streamlit as st
import requests

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI Talent Agent", layout="wide")

# ---------------- CUSTOM UI STYLE ----------------
st.markdown("""
<style>

body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}

.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #FFD700;
    margin-bottom: 20px;
}

.card {
    background: rgba(255,255,255,0.06);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid silver;
    margin-bottom: 15px;
    box-shadow: 0px 0px 10px rgba(255,215,0,0.2);
}

.match {
    color: #00BFFF;
    font-weight: bold;
}

.interest {
    color: #FFD700;
    font-weight: bold;
}

.final {
    color: #C0C0C0;
    font-weight: bold;
}

.stButton>button {
    background: linear-gradient(90deg, #FFD700, #C0C0C0);
    color: black;
    font-weight: bold;
    border-radius: 10px;
    padding: 10px 20px;
}

textarea {
    border-radius: 10px !important;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown('<div class="title">🤖 AI Talent Scouting Agent</div>', unsafe_allow_html=True)

# ---------------- INPUT ----------------
jd = st.text_area("📄 Paste Job Description Here", height=150)

# ---------------- BUTTON ----------------
if st.button("🚀 Analyze Candidates"):

    if jd.strip() == "":
        st.warning("Please enter a Job Description")
    else:
        try:
            with st.spinner("Analyzing candidates..."):

                res = requests.post(
                    "http://localhost:8000/analyze",
                    json={"jd": jd}
                )

                # ---------------- ERROR HANDLING ----------------
                if res.status_code != 200:
                    st.error(f"Backend Error: {res.text}")
                else:
                    data = res.json()
                    st.write(data)

                    if isinstance(data, dict) and "error" in data:
                        st.error(data["error"])
                    else:

                        st.success("Analysis Complete ✅")

                        # ---------------- LAYOUT ----------------
                        col1, col2 = st.columns(2)

                        data = data.get("results", [])
                        for i, c in enumerate(data):
                            col = col1 if i % 2 == 0 else col2

                            with col:
                                st.markdown(f"""
                                <div class="card">
                                    <h3>👤 {c['name']}</h3>
                                    <p class="match">Match Score: {c['match_score']}</p>
                                    <p class="interest">Interest Score: {c['interest_score']}</p>
                                    <p class="final">Final Score: {round(c['final_score'],2)}</p>
                                </div>
                                """, unsafe_allow_html=True)

                                st.progress(int(c["final_score"]))

        except Exception as e:
            st.error(f"Connection Error: {str(e)}")