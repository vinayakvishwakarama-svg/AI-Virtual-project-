import texttospeecch
import speechtotext
import datetime
import webbrowser


def Action(data):
    user_data = data.lower()

    if "what is your name" in user_data:
        texttospeecch.text_to_speech("My Name Is Virtual Assistant")
        return "My Name Is Virtual Assistant"

    elif "hello" in user_data or "hye" in user_data:
        texttospeecch.text_to_speech("hey , sir How i can help you")
        return "hey , sir How i can help you"

    elif "good moring" in user_data:
        texttospeecch.text_to_speech("good morning sir")
        return "good morning sir"

    elif "time now" in user_data:
        current_time = datetime.datetime.now()
        Time = (str)(current_time) + "Hour:", (str)(current_time.minute) + "Minute"
        texttospeecch.text_to_speech(Time)
        return Time

    elif "shutdown" in user_data:
        texttospeecch.text_to_speech("Ok Sir")
        return "Ok Sir"

    elif "play music" in user_data:
        webbrowser.open("https://gaana.com/")
        texttospeecch.text_to_speech("gaana.com is now ready for you")
        return "gaana.com is now ready for you"

    elif "open youtube" in user_data:
        webbrowser.open("https://youtube.com/")
        texttospeecch.text_to_speech("youtube.com is now ready for you")
        return "youtube.com is now ready for you"

    elif "open google" in user_data:
        webbrowser.open("https://goggle.com/")
        texttospeecch.text_to_speech("goggle.com is now ready for you")
        return "goggle.com is now ready for you"

    elif "show engineering colleges" in user_data:
        webbrowser.open("college.html")
        texttospeecch.text_to_speech("here is all details of engineering colleges is now ready for you")
        return "here is all details of engineering colleges is now ready for you"

    else:
        texttospeecch.text_to_speech("I am not able to understand")
        return "I am not able to understand"