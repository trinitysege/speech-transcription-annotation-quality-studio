from pathlib import Path
import pandas as pd
import streamlit as st
from speech_annotator import load_tasks, validate_annotation, word_error_rate

ROOT = Path(__file__).parent
st.set_page_config(page_title="Speech Annotation Studio", layout="wide")
st.title("Speech Transcription & Annotation Quality Studio")
st.caption("Portfolio simulation • Audio transcription • Speaker labels • Timestamps • QA review")

tasks = load_tasks(ROOT / "data" / "speech_tasks.csv")
task_id = st.sidebar.selectbox("Choose an audio task", tasks["task_id"].tolist())
row = tasks[tasks.task_id == task_id].iloc[0].to_dict()
audio_path = ROOT / "data" / "audio" / row["audio_file"]

st.subheader(f"{task_id} — {row['scenario']}")
st.write(f"**Language:** {row['language']} · **Expected speakers:** {row['speaker_count']} · **Audio duration:** {row['duration_seconds']} seconds")
if audio_path.exists():
    st.audio(audio_path.read_bytes(), format="audio/mp3")
else:
    st.error("The sample audio file is missing from this repository.")

st.info("Listen to the audio and create a human transcript. The reference transcript below is hidden until you choose to reveal it for QA practice.")
with st.expander("Reveal reference transcript (training / QA only)"):
    st.write(row["reference_transcript"])

st.markdown("### Create an annotation")
with st.form("annotation_form"):
    transcript = st.text_area("Transcript", value=row["starter_transcript"], height=130,
                              help="Enter the words that are audible. Use punctuation naturally; do not invent unclear words.")
    c1, c2, c3 = st.columns(3)
    with c1:
        speaker = st.selectbox("Speaker", ["Speaker 1", "Speaker 2", "Unknown"])
    with c2:
        start = st.number_input("Start time (seconds)", min_value=0.0, max_value=float(row["duration_seconds"]), value=0.0, step=0.1)
    with c3:
        end = st.number_input("End time (seconds)", min_value=0.0, max_value=float(row["duration_seconds"]), value=float(row["duration_seconds"]), step=0.1)
    tags = st.multiselect("Annotation tags", ["clean_speech", "background_noise", "uncertain_word", "overlapping_speech", "proper_noun", "number_or_date"])
    confidence = st.slider("Transcriber confidence", 1, 5, 4)
    notes = st.text_area("Reviewer notes")
    submitted = st.form_submit_button("Validate and save annotation")
if "saved_annotations" not in st.session_state:
    st.session_state.saved_annotations = {}
if submitted:
    payload = {
        "task_id": task_id, "speaker": speaker, "start_seconds": start, "end_seconds": end,
        "transcript": transcript, "tags": ";".join(tags), "confidence": confidence, "notes": notes
    }
    errors = validate_annotation(payload, float(row["duration_seconds"]))
    if errors:
        for error in errors:
            st.error(error)
    else:
        st.session_state.saved_annotations[task_id] = payload
        st.success("Annotation validated and saved for this browser session.")

st.markdown("### Quality review")
c1, c2 = st.columns(2)
with c1:
    candidate = transcript if submitted else row["starter_transcript"]
    st.metric("Reference word count", len(row["reference_transcript"].split()))
    st.metric("Current transcript word count", len(candidate.split()))
with c2:
    st.metric("Word error rate", f"{word_error_rate(row['reference_transcript'], candidate):.1%}")
    st.caption("WER is a training comparison against the supplied synthetic reference. It is not a complete measure of annotation quality.")

if st.session_state.saved_annotations:
    st.markdown("### Saved annotation queue")
    out = pd.DataFrame(st.session_state.saved_annotations.values())
    st.dataframe(out, use_container_width=True)
    st.download_button("Export annotations CSV", out.to_csv(index=False), "speech_annotations.csv", "text/csv")
