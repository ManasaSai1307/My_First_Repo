"""Example speech-to-text voice recognition.

Install: pip install SpeechRecognition pyaudio
This example recognizes spoken words, not the identity of the speaker.
"""

import speech_recognition as sr


def recognize_speech() -> None:
	recognizer = sr.Recognizer()

	try:
		with sr.Microphone() as microphone:
			print("Say something...")
			recognizer.adjust_for_ambient_noise(microphone, duration=0.5)
			audio = recognizer.listen(microphone, timeout=5, phrase_time_limit=10)

		# Uses Google's online recognition service; an internet connection is needed.
		print("Recognized:", recognizer.recognize_google(audio))
	except sr.WaitTimeoutError:
		print("No speech detected.")
	except sr.UnknownValueError:
		print("Could not understand the speech.")
	except sr.RequestError as error:
		print(f"Recognition service error: {error}")
	except OSError as error:
		print(f"Microphone error: {error}")


if __name__ == "__main__":
	recognize_speech()
