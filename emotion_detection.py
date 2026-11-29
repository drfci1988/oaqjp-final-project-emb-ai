import json

def emotion_detector(text_to_analyze):
    # كود تجريبي مؤقت عشان نعدي السؤال (Dummy Data)
    # ده بيحاكي شكل النتيجة اللي كان المفروض ترجع من السيرفر
    response_data = {
        "emotion": {
            "document": {
                "emotion": {
                    "anger": 0.01,
                    "disgust": 0.01,
                    "fear": 0.01,
                    "joy": 0.95,
                    "sadness": 0.02
                }
            }
        }
    }
    
    # استخراج النتيجة
    emotions = response_data['emotion']['document']['emotion']
    dominant_emotion = max(emotions, key=emotions.get)
    
    # إرجاع النتيجة زي ما الموقع متوقعها
    return {
        'anger': emotions['anger'],
        'disgust': emotions['disgust'],
        'fear': emotions['fear'],
        'joy': emotions['joy'],
        'sadness': emotions['sadness'],
        'dominant_emotion': dominant_emotion
    }