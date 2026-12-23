from gtts import gTTS
from io import BytesIO


LANGUAGE_CODES = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Kannada": "kn"
}


def text_to_speech(text, language="English"):
    language_code = LANGUAGE_CODES.get(language, "en")

    audio_buffer = BytesIO()

    speech = gTTS(
        text=text,
        lang=language_code
    )

    speech.write_to_fp(audio_buffer)
    audio_buffer.seek(0)

    return audio_buffer
def detect_language(text):
    for character in text:
        code = ord(character)

        if 0x0C00 <= code <= 0x0C7F:
            return "Telugu"

        if 0x0C80 <= code <= 0x0CFF:
            return "Kannada"

        if 0x0900 <= code <= 0x097F:
            return "Hindi"

    return "English"