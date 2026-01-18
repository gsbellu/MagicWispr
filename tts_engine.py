import os
from google.cloud import texttospeech
import winsound
import logging

def text_to_speech(text):
    """
    Converts text to speech using Google Cloud Text-to-Speech API.
    Returns the audio data (bytes) if successful, None otherwise.
    """
    
    # Check for credentials
    if "GOOGLE_APPLICATION_CREDENTIALS" not in os.environ:
        cred_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "credentials.json")
        if os.path.exists(cred_path):
            os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = cred_path
            logging.info(f"Loaded credentials from: {cred_path}")
        else:
            logging.error("credentials.json not found.")
            return None

    try:
        if len(text) > 4096:
            logging.warning(f"Text too long ({len(text)} chars). Truncating to 4096 chars.")
            text = text[:4096]

        client = texttospeech.TextToSpeechClient()

        input_text = texttospeech.SynthesisInput(text=text)

        voice = texttospeech.VoiceSelectionParams(
            language_code="en-US",
            name="en-US-Wavenet-D",
            ssml_gender=texttospeech.SsmlVoiceGender.NEUTRAL
        )

        # Request LINEAR16 (WAV) which winsound can play natively
        audio_config = texttospeech.AudioConfig(
            audio_encoding=texttospeech.AudioEncoding.LINEAR16
        )

        response = client.synthesize_speech(
            request={"input": input_text, "voice": voice, "audio_config": audio_config}
        )

        return response.audio_content

    except Exception as e:
        logging.error(f"TTS API Error: {e}", exc_info=True)
        return None

def play_audio(audio_data):
    """Plays the audio data directly from memory using native Windows API."""
    if not audio_data:
        logging.warning("play_audio called with empty data.")
        return
        
    try:
        # winsound.PlaySound can play pure bytes if SND_MEMORY is set
        # Using synchronous playback (removing SND_ASYNC) because we are already in a thread
        # and async memory playback can cause RuntimeErrors in some environments.
        winsound.PlaySound(audio_data, winsound.SND_MEMORY)
    except Exception as e:
        logging.error(f"Audio Playback Error: {e}", exc_info=True)
