# Speech Transcription and Annotation Quality Studio


> **Portfolio directory:** [View the complete AI & Data Work Portfolio](https://github.com/trinitysege/python-data-annotation-validation-tool/blob/main/EMPLOYER_PORTFOLIO.md) for all 12 demonstrations, role mapping and live app links.

[![CI](https://github.com/trinitysege/speech-transcription-annotation-quality-studio/actions/workflows/tests.yml/badge.svg)](https://github.com/trinitysege/speech-transcription-annotation-quality-studio/actions/workflows/tests.yml) [![Deploy to Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy?repository=trinitysege%2Fspeech-transcription-annotation-quality-studio&branch=main&mainModule=app.py)

An interactive practice environment for **Speech Annotators, Transcriptionists and Audio Data QA Reviewers**. Users listen to short audio clips, enter transcripts, apply speaker labels and timestamps, add annotation tags, and export structured work.

## What is included
- Three short synthetic speech clips generated for this portfolio demonstration.
- Audio playback in the browser.
- Human transcript entry with speaker, start/end timestamps, confidence and tags.
- Validation of transcript presence, supported speaker labels and timestamp boundaries.
- Word Error Rate (WER) comparison against a supplied reference transcript.
- CSV export of completed annotation records.
- Automated tests and GitHub Actions CI.

## Run locally
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Practical job simulation
1. Select an audio task and listen to the recording.
2. Transcribe the audible speech without inventing unclear words.
3. Assign a speaker and time interval.
4. Tag relevant issues such as uncertain words, background noise or numbers.
5. Validate the annotation and compare it with the reference transcript.
6. Export the completed annotation CSV for downstream review.

## Results demonstrated
The tool produces structured transcript records with timestamps, speaker attribution, confidence and quality tags. WER provides a repeatable lexical comparison against the supplied reference, while human review remains responsible for context, punctuation, speaker attribution and annotation policy.

## Important limitations
The bundled audio is **synthetic text-to-speech generated for demonstration**, not recordings of real speakers or a representative accent dataset. The application does not perform automatic speech recognition. The user performs the transcription. WER does not measure every dimension of transcript quality and can be sensitive to tokenization and punctuation choices.

## Screenshots
Capture the audio player, annotation form and exported review table. Save genuine captures in `screenshots/` and embed them here.

## CI
GitHub Actions installs requirements and runs the unit tests on pushes and pull requests.


## Live public demo

**[Launch Speech Transcription and Annotation Quality Studio](https://trinitysege-speech-transcription-annotation-quality--app-pupau0.streamlit.app/)**

This application is hosted on Streamlit Community Cloud. The source code, sample data, setup instructions and automated tests are available in this repository. Test the audio, editing or chatbot-review workflow and its export features before using the demo as an employment sample.
