import base64
import json
from flask import Flask, render_template, request
from flask_cors import CORS
import os
from worker import speech_to_text, text_to_speech, watsonx_process_message

app = Flask(__name__)
cors = CORS(app, resources={r"/*": {"origins": "*"}})

# Maps each target language to a matching Watson TTS voice
LANGUAGE_VOICES = {
    "Spanish": "es-ES_EnriqueV3Voice",
    "French": "fr-FR_ReneeV3Voice",
    "Italian": "it-IT_FrancescaV3Voice",
    "Portuguese": "pt-BR_IsabelaV3Voice",
}


@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')



@app.route('/speech-to-text', methods=['POST'])
def speech_to_text_route():
    print("processing Speech-to-Text")
    audio_binary = request.data
    text = speech_to_text(audio_binary)
    response = app.response_class(
        response=json.dumps({'text': text}),
        status=200,
        mimetype='application/json'
    )
    return response


@app.route('/process-message', methods=['POST'])
def process_message_route():
    user_message = request.json['userMessage']
    language = request.json.get('language', 'Spanish')
    if language not in LANGUAGE_VOICES:  # reject anything unexpected
        language = 'Spanish'
    voice = LANGUAGE_VOICES[language]

    watsonx_response_text = watsonx_process_message(user_message, language)
    watsonx_response_text = os.linesep.join(
        [s for s in watsonx_response_text.splitlines() if s]
    )

    watsonx_response_speech = text_to_speech(watsonx_response_text, voice)
    watsonx_response_speech = base64.b64encode(watsonx_response_speech).decode('utf-8')

    response = app.response_class(
        response=json.dumps({
            "watsonxResponseText": watsonx_response_text,
            "watsonxResponseSpeech": watsonx_response_speech
        }),
        status=200,
        mimetype='application/json'
    )
    return response


if __name__ == "__main__":
    app.run(port=8000, host='0.0.0.0')