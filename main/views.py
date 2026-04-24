from django.shortcuts import render, HttpResponse
from deep_translator import GoogleTranslator

def home(request):
    translation = None
    text = ""

    if request.method == "POST":
        text = request.POST.get("translate")
        language = request.POST.get("language")

        translation = GoogleTranslator(
            source='auto',
            target=language
        ).translate(text)

    return render(request, "main/index.html", {"translation": translation,"text": text})