import re
import unicodedata


def clean_text(text):
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("ـ", "")
    text = re.sub(r" +", " ", text)
    return text


if __name__ == "__main__":
    sample = "العيـــادة     مفتوحة\nﻻ"
    print(repr(clean_text(sample)))