
import io
import speech_recognition as sr


LANGUAGE_CODES = {
    "English": "en-IN",
    "Telugu": "te-IN",
    "Hindi": "hi-IN",
    "Kannada": "kn-IN"
}


def recognize_speech(audio_bytes, language="English"):
    recognizer = sr.Recognizer()

    try:
        audio_file = sr.AudioFile(io.BytesIO(audio_bytes))

        with audio_file as source:
            audio = recognizer.record(source)

        language_code = LANGUAGE_CODES.get(language, "en-IN")

        text = recognizer.recognize_google(
            audio,
            language=language_code
        )

        return text

    except sr.UnknownValueError:
        return "Sorry, I could not understand your speech."

    except sr.RequestError:
        return "Speech recognition service is unavailable."

    except Exception as error:
        return f"Audio processing error: {error}"

