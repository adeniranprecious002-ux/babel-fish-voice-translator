# Babel Fish: Voice Translator with Watsonx

A voice translation web app. Speak or type an English sentence, pick a target language, and the app translates it and reads the result aloud.

Built on the IBM Skills Network guided project *Babel Fish with LLM STT TTS*, extended with a target-language selector that also picks the matching voice.

![Demo](images/working_app.png) 

## How it works

```
Microphone -> Watson Speech-to-Text -> Watsonx (Mistral) -> Watson Text-to-Speech -> Audio playback
   or typed text ------------------------^
```

1. The browser records audio (or takes typed text) and sends it to the Flask backend.
2. **Speech-to-Text** transcribes the audio (`en-US_Multimedia` model).
3. **Watsonx** (`mistralai/mistral-small-3-1-24b-instruct-2503`) translates the text into the selected language.
4. **Text-to-Speech** converts the translation into audio using a voice that matches the language.
5. The frontend shows the translated text and plays the audio.

## Features

- Voice input (microphone) and text input
- Translate English into Spanish, French, Italian or Portuguese
- Voice automatically matched to the selected language
- Replay button on every message
- Light and dark mode

## Tech stack

- **Backend:** Python, Flask, Flask-CORS
- **AI:** IBM watsonx.ai (`ibm-watsonx-ai`), IBM Watson Speech Libraries for Embed (STT and TTS)
- **Frontend:** HTML, CSS, JavaScript, jQuery, Bootstrap, Font Awesome

## Project structure

```
translator-with-voice-and-watsonx/
├── server.py            # Flask routes and language-to-voice map
├── worker.py            # Speech-to-Text, Text-to-Speech and Watsonx calls
├── requirements.txt
├── templates/
│   └── index.html       # UI layout and language dropdown
└── static/
    ├── script.js        # Recording, requests, playback
    └── style.css
```

## Getting started

### Option 1: IBM Skills Network Cloud IDE (easiest)

The lab environment provides free Watsonx access (`project_id="skills-network"`) and hosted STT/TTS endpoints, so no credentials are needed.

```bash
python3.11 -m venv my_env
source my_env/bin/activate
pip install -r requirements.txt
python server.py
```

Then open the app on port 8000.

### Option 2: Run it yourself

The lab's hosted endpoints and free Watsonx access **do not work outside the lab**. You will need:

1. A Watsonx API key and project ID. In `worker.py`, set `PROJECT_ID` and pass `api_key` to `Credentials`.
2. Your own Watson Speech-to-Text and Text-to-Speech services. Update `base_url` in `speech_to_text` and `text_to_speech` in `worker.py`.

Never commit API keys. Load them from environment variables or a `.env` file that is listed in `.gitignore`.

## Usage

1. Choose a language in the **Translate to** dropdown.
2. Type an English sentence and press Enter, or click the microphone, speak, and click again to stop.
3. Read the translation and listen to it. Click the speaker icon to replay.

## Configuration

Add or change languages in two places:

- `LANGUAGE_VOICES` in `server.py` (language name to TTS voice name)
- the `#language-select` dropdown in `templates/index.html`

Only use voices that exist on your TTS service. List them with:

```bash
curl https://<your-tts-url>/text-to-speech/api/v1/voices
```

## Limitations

- Speech input is English only (`en-US_Multimedia`).
- Only languages with a Watson TTS voice can be spoken aloud.
- Translation quality depends on the LLM and a short, single-sentence prompt.
- Flask's development server is not meant for production use.

## Possible next steps

- Support other input languages by adding more STT models
- Add more target languages and voices
- Remove the hidden legacy voice dropdown
- Deploy to IBM Code Engine (see the guided project)

## Credits

Based on the IBM Skills Network guided project *Babel Fish with LLM STT TTS* by Talha Siddiqui, Rohit Arora and Vicky Kuo. The original lab content is licensed under Apache 2.0.