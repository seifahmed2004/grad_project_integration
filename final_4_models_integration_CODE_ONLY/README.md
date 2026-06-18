# FINAL 4 MODELS INTEGRATION — CODE ONLY

This package excludes heavy model weights. Copy the model files into `models/` using the exact names in `models/README_PUT_MODELS_HERE.txt`.

# Graduation Project — Final 4 Models Integration

This is a VS Code–ready integration folder for the final graduation project models.

## Included models

| Module | Included file | Notes |
|---|---|---|
| Sign Language → Text | `models/asl_landmark_best_v3.pth` | Landmark Transformer, 200 isolated ASL signs |
| Text → Speech | `models/best_tts_acoustic.zip` | Tacotron-style acoustic model |
| Speech → Text | `models/best_speech_model.pth.zip` | CNN + 3-layer BiLSTM + CTC |
| Age/Gender | age + gender + YOLO face detector files | Face detection + age/gender prediction |
| Big TTS vocoder | **Not included** | Put the 784MB model as `models/vocoder_best.pt` if available |

If the big vocoder is missing, TTS still works using Griffin-Lim fallback.

---

## Project structure

```text
final_4_models_integration/
├── backend/
│   └── app.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
├── interfaces/
│   ├── sign_language_interface.py
│   ├── tts_interface.py
│   ├── speech_interface.py
│   └── age_gender_interface.py
├── models/
├── samples/
├── uploads/
├── outputs/
├── main.py
├── cli.py
└── requirements.txt
```

---

## Setup in VS Code

Open this folder in VS Code, then run:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Mac/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the full app:

```bash
python main.py
```

Open:

```text
http://127.0.0.1:8000
```

---

## Where to put the missing 784MB model

Put it here:

```text
models/vocoder_best.pt
```

If the filename is different, either rename it to `vocoder_best.pt`, or set an environment variable:

Windows PowerShell:

```powershell
$env:VOCODER_CHECKPOINT_PATH="models/your_big_vocoder_file.pt"
python main.py
```

Mac/Linux:

```bash
VOCODER_CHECKPOINT_PATH="models/your_big_vocoder_file.pt" python main.py
```

---

## Frontend demo tools

The simple frontend supports:

1. Single Sign Video → Text
2. Multi-Sign Video → Sentence
3. Sign Video → Text → Speech
4. Text → Speech
5. Speech → Text
6. Image → Age/Gender

---

## Backend endpoints

| Endpoint | Method | Input |
|---|---|---|
| `/api/status` | GET | none |
| `/api/sign/single` | POST | `video` |
| `/api/sign/sentence` | POST | `video` |
| `/api/sign/tts` | POST | `video`, `sentence_mode` |
| `/api/tts` | POST | `text` |
| `/api/speech` | POST | `audio` |
| `/api/age-gender` | POST | `image` |

---

## Important demo note

The sign sentence mode is a controlled demo mode. The signer should pause briefly between signs so the system can split the video into segments.

Recommended demo phrase:

```text
MYSELF + WANT1 + DINNER1 → I want dinner.
```

---

## Quick CLI tests

```bash
python cli.py tts --text "I want dinner" --output outputs/test.wav
python cli.py speech --audio samples/sample_audio.wav
python cli.py age-gender --image samples/sample_person.jpg
python cli.py sign --video samples/sample_sign_video.mp4
```

For multi-sign sentence:

```bash
python cli.py sign --video samples/sample_sign_video.mp4 --sentence
```
