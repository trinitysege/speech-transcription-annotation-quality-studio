import pandas as pd

REQUIRED_TASK_COLUMNS = {
    "task_id", "scenario", "audio_file", "language", "speaker_count",
    "duration_seconds", "starter_transcript", "reference_transcript"
}

def load_tasks(path):
    df = pd.read_csv(path).fillna("")
    missing = REQUIRED_TASK_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if df["task_id"].duplicated().any():
        raise ValueError("task_id values must be unique")
    return df

def validate_annotation(annotation, duration):
    issues = []
    transcript = str(annotation.get("ranscript", ""))).strip()
    if not transcript:
        issues.append("Transcript cannot be empty.")
    try:
        start = float(annotation.get("start_seconds", -1))
        end = float(annotation.get("end_seconds", -1))
        if start < 0 or end <= start or end > float(duration):
            issues.append("Timestamps must satisfy 0 <= start < end <= audio duration.")
    except (TypeError, ValueError):
        issues.append("Timestamps must be numeric.")
    if annotation.get("speaker") not in {"Speaker 1", "Speaker 2", "Unknown"}:
        issues.append("Choose a supported speaker label.")
    try:
        confidence = int(annotation.get("confidence", 0))
        if not 1 <= confidence <= 5:
            issues.append("Confidence must be between 1 and 5.")
    except (TypeError, ValueError):
        issues.append("Confidence must be an integer from 1 to 5.")
    return issues

def word_error_rate(reference, hypothesis):
    ref = str(reference).lower().split()
    hyp = str(hypothesis).lower().split()
    if not ref:
        return 0.0 if not hyp else 1.0
    previous = list(range(len(hyp) + 1))
    for i, token in enumerate(ref, start=1):
        current = [i]
        for j, candidate in enumerate(hyp, start=1):
            cost = 0 if token == candidate else 1
            current.append(min(current[-1] + 1, previous[j] + 1, previous[j - 1] + cost))
        previous = current
    return previous[-1] / len(ref)
