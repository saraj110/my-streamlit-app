from pathlib import Path

import pandas as pd
import streamlit as st

from engine import analyze_sleep_disorder
from rules import RULES


st.set_page_config(
    page_title="Sleep Disorder Advisory System",
    page_icon="🌙",
    layout="wide"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
    html, body, [data-testid="stAppViewContainer"], .stApp {
        background: linear-gradient(180deg, #17263b 0%, #203654 55%, #2b4668 100%) !important;
        color: #eef5ff !important;
    }

    header[data-testid="stHeader"] {
        background: rgba(23, 38, 59, 0.90) !important;
        border-bottom: 1px solid rgba(255,255,255,0.08);
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1250px;
    }

    h1, h2, h3, h4, p, label, span {
        color: #eef5ff !important;
    }

    .stImage img {
        border-radius: 22px;
        border: 1px solid rgba(255,255,255,0.18);
        box-shadow: 0 12px 28px rgba(0,0,0,0.25);
        max-height: 520px;
        object-fit: cover;
    }

    div[data-testid="stMetric"] {
        background: rgba(255,255,255,0.07);
        border: 1px solid rgba(255,255,255,0.12);
        padding: 18px;
        border-radius: 18px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.14);
    }

    div[data-testid="stMetricValue"] {
        color: #8fd0ff !important;
        font-weight: 900;
        font-size: 26px !important;
    }

    div[data-testid="stMetricLabel"] {
        color: #dce9ff !important;
        font-weight: 700;
    }

    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #4b88ff, #5bb3ff);
        color: white;
        border: none;
        border-radius: 14px;
        padding: 13px 18px;
        font-size: 16px;
        font-weight: 800;
        box-shadow: 0 8px 18px rgba(0,0,0,0.18);
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #3c78ec, #4ea9fb);
        color: white;
    }

    .stSelectbox label, .stNumberInput label, .stSlider label {
        color: #e6f0ff !important;
        font-weight: 700;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------
if "current_step" not in st.session_state:
    st.session_state.current_step = 1

if "last_analysis" not in st.session_state:
    st.session_state.last_analysis = None

if "show_result_page" not in st.session_state:
    st.session_state.show_result_page = False

TOTAL_STEPS = 4

FIELD_KEYS = [
    "age", "gender", "bmi_category", "sleep_hours", "duration_weeks", "high_bp",
    "sleep_delay", "night_wakeup", "wake_too_early", "day_sleepiness", "snoring",
    "breathing_pause", "morning_headache", "dry_mouth", "long_sleep_still_tired",
    "stress", "mood_anxiety", "concentration_problem", "screen_usage", "caffeine",
    "alcohol_sedatives", "naps", "exercise_late", "bedroom_environment",
    "leg_discomfort", "relief_moving_legs", "leg_symptoms_evening", "sleep_attacks",
    "cataplexy", "sleep_paralysis", "hallucinations_sleep", "irregular_schedule",
    "shift_work", "weekend_difference", "late_bedtime", "difficulty_waking",
    "nightmares", "sleepwalking", "abnormal_behaviour", "injury_sleep", "talking_moving"
]


def next_step():
    if st.session_state.current_step < TOTAL_STEPS:
        st.session_state.current_step += 1


def previous_step():
    if st.session_state.current_step > 1:
        st.session_state.current_step -= 1


def start_new_assessment():
    for key in FIELD_KEYS:
        if key in st.session_state:
            del st.session_state[key]

    st.session_state.current_step = 1
    st.session_state.last_analysis = None
    st.session_state.show_result_page = False


def go_back_to_assessment():
    st.session_state.show_result_page = False


def build_facts_from_state():
    return {
        "age": st.session_state.get("age", 20),
        "gender": st.session_state.get("gender", "Female"),
        "bmi_category": st.session_state.get("bmi_category", "Normal"),
        "sleep_hours": st.session_state.get("sleep_hours", 6),
        "duration_weeks": st.session_state.get("duration_weeks", 2),
        "high_bp": st.session_state.get("high_bp", "No"),

        "sleep_delay": st.session_state.get("sleep_delay", "No"),
        "night_wakeup": st.session_state.get("night_wakeup", "No"),
        "wake_too_early": st.session_state.get("wake_too_early", "No"),
        "day_sleepiness": st.session_state.get("day_sleepiness", "No"),
        "snoring": st.session_state.get("snoring", "No"),
        "breathing_pause": st.session_state.get("breathing_pause", "No"),
        "morning_headache": st.session_state.get("morning_headache", "No"),
        "dry_mouth": st.session_state.get("dry_mouth", "No"),
        "long_sleep_still_tired": st.session_state.get("long_sleep_still_tired", "No"),

        "stress": st.session_state.get("stress", "Low"),
        "mood_anxiety": st.session_state.get("mood_anxiety", "No"),
        "concentration_problem": st.session_state.get("concentration_problem", "No"),
        "screen_usage": st.session_state.get("screen_usage", "Low"),
        "caffeine": st.session_state.get("caffeine", "No"),
        "alcohol_sedatives": st.session_state.get("alcohol_sedatives", "No"),
        "naps": st.session_state.get("naps", "No"),
        "exercise_late": st.session_state.get("exercise_late", "No"),
        "bedroom_environment": st.session_state.get("bedroom_environment", "Good"),

        "leg_discomfort": st.session_state.get("leg_discomfort", "No"),
        "relief_moving_legs": st.session_state.get("relief_moving_legs", "No"),
        "leg_symptoms_evening": st.session_state.get("leg_symptoms_evening", "No"),
        "sleep_attacks": st.session_state.get("sleep_attacks", "No"),
        "cataplexy": st.session_state.get("cataplexy", "No"),
        "sleep_paralysis": st.session_state.get("sleep_paralysis", "No"),
        "hallucinations_sleep": st.session_state.get("hallucinations_sleep", "No"),
        "irregular_schedule": st.session_state.get("irregular_schedule", "No"),
        "shift_work": st.session_state.get("shift_work", "No"),
        "weekend_difference": st.session_state.get("weekend_difference", "No"),
        "late_bedtime": st.session_state.get("late_bedtime", "No"),
        "difficulty_waking": st.session_state.get("difficulty_waking", "No"),
        "nightmares": st.session_state.get("nightmares", "No"),
        "sleepwalking": st.session_state.get("sleepwalking", "No"),
        "abnormal_behaviour": st.session_state.get("abnormal_behaviour", "No"),
        "injury_sleep": st.session_state.get("injury_sleep", "No"),
        "talking_moving": st.session_state.get("talking_moving", "No"),
    }


# ---------------- RESULT PAGE ----------------
if st.session_state.show_result_page and st.session_state.last_analysis is not None:
    analysis = st.session_state.last_analysis
    top = analysis["top_result"]

    st.title("Result Dashboard")
    st.write(
        "Final advisory output generated through expert rules, certainty factor scoring, "
        "conflict resolution, and explainable reasoning."
    )

    col_back, col_new = st.columns(2)

    with col_back:
        st.button("Back to Assessment", on_click=go_back_to_assessment)

    with col_new:
        st.button("Start New Assessment", on_click=start_new_assessment)

    st.divider()

    c1, c2, c3 = st.columns(3)
    c1.metric("Top Advisory Result", top["disorder"])
    c2.metric("Confidence Score", f"{top['score']}%")
    c3.metric("Severity", top["severity"])

    st.progress(min(top["score"] / 100, 1.0))

    if top["severity"] == "High":
        st.error("High advisory level detected. Professional medical consultation is recommended.")
    elif top["severity"] == "Moderate":
        st.warning("Moderate advisory level detected. Improve habits and monitor symptoms.")
    else:
        st.success("Low advisory level detected based on the given answers.")

    st.subheader("Advisory Summary")
    st.write(top["info"])

    st.subheader("Recommendations")
    rec_cols = st.columns(2)

    for index, rec in enumerate(top["recommendations"]):
        with rec_cols[index % 2]:
            st.info(rec)

    st.subheader("Disorder Score Chart")

    result_df = pd.DataFrame([
        {
            "Disorder": item["disorder"],
            "Confidence Score": item["score"],
            "Severity": item["severity"],
            "Matched Rules": item["matched_rules"]
        }
        for item in analysis["all_results"]
    ])

    chart_df = result_df.set_index("Disorder")[["Confidence Score"]]
    st.bar_chart(chart_df)

    with st.expander("View detailed score table"):
        st.dataframe(result_df, use_container_width=True)

    st.subheader("Explainable Reasoning")
    top_rules = analysis["fired_rules"].get(top["disorder"], [])

    if top_rules:
        for rule in top_rules[:5]:
            st.write(f"**{rule['rule_id']}** — {rule['description']} | CF: {rule['cf']}")
    else:
        st.info("No strong rule was fired for this result.")

    with st.expander("Show complete reasoning trace"):
        for disorder, fired in analysis["fired_rules"].items():
            st.markdown(f"#### {disorder}")
            for rule in fired:
                st.write(f"**{rule['rule_id']}** — {rule['description']} | CF: {rule['cf']}")

    st.subheader("Inference Summary")
    s1, s2, s3, s4 = st.columns(4)

    s1.metric("Total Rules", analysis["total_rules"])
    s2.metric("Fired Rules", analysis["total_fired_rules"])
    s3.metric("Method", "Forward Chaining")
    s4.metric("Top Score", f"{top['score']}%")

    with st.expander("Conflict Resolution Strategy"):
        for strategy_step in analysis["conflict_resolution"]:
            st.write(strategy_step)

    st.stop()


# ---------------- MAIN PAGE ----------------
image_path = Path("sleep_health.png")

st.title("Sleep Disorder Advisory System")

st.write(
    "A professional expert-system dashboard for sleep disorder screening using "
    "rule-based reasoning, certainty factors, and explainable decision support."
)

if image_path.exists():
    st.image(str(image_path), use_container_width=True)
else:
    st.error("Image not found. Place sleep_health.png in the same folder as app.py.")

st.divider()

st.subheader("System Overview")

overview_col1, overview_col2, overview_col3, overview_col4 = st.columns(4)

overview_col1.metric("Knowledge Base", f"{len(RULES)} Rules")
overview_col2.metric("Inference Engine", "Forward Chaining")
overview_col3.metric("Reasoning Type", "Explainable")
overview_col4.metric("Assessment Mode", "Step-wise")

st.subheader("Project Stack")

stack_col1, stack_col2, stack_col3, stack_col4 = st.columns(4)

stack_col1.metric("Language", "Python")
stack_col2.metric("Interface", "Streamlit")
stack_col3.metric("IDE", "IntelliJ IDEA")
stack_col4.metric("Advanced Feature", "Certainty Factor")

st.info(
    "This expert system is intended for educational and advisory use only. "
    "It does not replace professional medical diagnosis or treatment."
)

step = st.session_state.current_step

step_names = {
    1: "Basic Information",
    2: "Sleep Symptoms",
    3: "Lifestyle & Routine",
    4: "Advanced Sleep Signs"
}

st.subheader("Sleep Assessment")
st.write(f"Step {step} of {TOTAL_STEPS}: {step_names[step]}")
st.progress(step / TOTAL_STEPS)


# ---------------- STEP 1 ----------------
if step == 1:
    st.subheader("Basic Information")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.number_input("Age", min_value=10, max_value=100, value=20, key="age")
        st.selectbox("Gender", ["Female", "Male", "Other"], key="gender")

    with c2:
        st.selectbox("BMI / Body Type", ["Normal", "Overweight", "Obese"], key="bmi_category")
        st.slider("Sleep hours per night", 0, 12, 6, key="sleep_hours")

    with c3:
        st.number_input("Symptoms duration in weeks", min_value=0, max_value=100, value=2, key="duration_weeks")
        st.selectbox("High blood pressure", ["No", "Yes"], key="high_bp")

    st.button("Next: Sleep Symptoms", on_click=next_step)


# ---------------- STEP 2 ----------------
elif step == 2:
    st.subheader("Sleep Symptoms")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.selectbox("Difficulty falling asleep", ["No", "Sometimes", "Often"], key="sleep_delay")
        st.selectbox("Night awakenings", ["No", "Sometimes", "Often"], key="night_wakeup")
        st.selectbox("Waking too early", ["No", "Sometimes", "Often"], key="wake_too_early")

    with c2:
        st.selectbox("Daytime sleepiness", ["No", "Mild", "Moderate", "Severe"], key="day_sleepiness")
        st.selectbox("Loud snoring", ["No", "Sometimes", "Often"], key="snoring")
        st.selectbox("Breathing pauses during sleep", ["No", "Yes"], key="breathing_pause")

    with c3:
        st.selectbox("Morning headache", ["No", "Sometimes", "Often"], key="morning_headache")
        st.selectbox("Dry mouth in morning", ["No", "Yes"], key="dry_mouth")
        st.selectbox("Long sleep but still tired", ["No", "Yes"], key="long_sleep_still_tired")

    b1, b2 = st.columns(2)

    with b1:
        st.button("Back", on_click=previous_step)

    with b2:
        st.button("Next: Lifestyle", on_click=next_step)


# ---------------- STEP 3 ----------------
elif step == 3:
    st.subheader("Lifestyle & Routine")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.selectbox("Stress level", ["Low", "Medium", "High"], key="stress")
        st.selectbox("Anxiety / mood disturbance", ["No", "Yes"], key="mood_anxiety")
        st.selectbox("Concentration problem", ["No", "Yes"], key="concentration_problem")

    with c2:
        st.selectbox("Screen usage before sleep", ["Low", "Medium", "High"], key="screen_usage")
        st.selectbox("Caffeine intake at night", ["No", "Sometimes", "Often"], key="caffeine")
        st.selectbox("Alcohol / sedatives before sleep", ["No", "Sometimes", "Often"], key="alcohol_sedatives")

    with c3:
        st.selectbox("Long/frequent naps", ["No", "Sometimes", "Often"], key="naps")
        st.selectbox("Late night exercise", ["No", "Sometimes", "Often"], key="exercise_late")
        st.selectbox("Bedroom environment", ["Good", "Average", "Poor"], key="bedroom_environment")

    b1, b2 = st.columns(2)

    with b1:
        st.button("Back", on_click=previous_step)

    with b2:
        st.button("Next: Advanced Signs", on_click=next_step)


# ---------------- STEP 4 ----------------
elif step == 4:
    st.subheader("Advanced Sleep Signs")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.selectbox("Leg discomfort at night", ["No", "Sometimes", "Often"], key="leg_discomfort")
        st.selectbox("Relief after moving legs", ["No", "Yes"], key="relief_moving_legs")
        st.selectbox("Leg symptoms worse at night", ["No", "Yes"], key="leg_symptoms_evening")

    with c2:
        st.selectbox("Sudden sleep attacks", ["No", "Sometimes", "Often"], key="sleep_attacks")
        st.selectbox("Muscle weakness with emotions", ["No", "Yes"], key="cataplexy")
        st.selectbox("Sleep paralysis", ["No", "Sometimes", "Often"], key="sleep_paralysis")
        st.selectbox("Dream-like hallucinations near sleep", ["No", "Yes"], key="hallucinations_sleep")

    with c3:
        st.selectbox("Irregular sleep schedule", ["No", "Sometimes", "Often"], key="irregular_schedule")
        st.selectbox("Shift work / night duty", ["No", "Yes"], key="shift_work")
        st.selectbox("Weekend-weekday sleep timing difference", ["No", "Yes"], key="weekend_difference")
        st.selectbox("Very late bedtime", ["No", "Sometimes", "Often"], key="late_bedtime")
        st.selectbox("Difficulty waking in morning", ["No", "Sometimes", "Often"], key="difficulty_waking")

    st.subheader("Parasomnia Signs")

    p1, p2, p3 = st.columns(3)

    with p1:
        st.selectbox("Frequent nightmares", ["No", "Sometimes", "Often"], key="nightmares")

    with p2:
        st.selectbox("Sleepwalking", ["No", "Yes"], key="sleepwalking")
        st.selectbox("Abnormal sleep behavior", ["No", "Yes"], key="abnormal_behaviour")

    with p3:
        st.selectbox("Injury during sleep", ["No", "Yes"], key="injury_sleep")
        st.selectbox("Talking/moving during sleep", ["No", "Sometimes", "Often"], key="talking_moving")

    b1, b2, b3 = st.columns(3)

    with b1:
        st.button("Back", on_click=previous_step)

    with b2:
        st.button("Reset Assessment", on_click=start_new_assessment)

    with b3:
        analyze_clicked = st.button("Analyze Sleep Disorder Risk")

        if analyze_clicked:
            facts = build_facts_from_state()
            st.session_state.last_analysis = analyze_sleep_disorder(facts)
            st.session_state.show_result_page = True
            st.rerun()