"""
Odobsiz so'zlar ro'yxati — O'zbek, Rus, Ingliz tillarida
"""

BAD_WORDS = [
    # O'zbekcha
    "ahmoq", "tentak", "esi past", "esiz", "nodon", "it", "eshak",
    "befayz", "bekor", "bema'ni", "besharm", "harom", "haromzoda",
    "yaramas", "yomon", "buzuq", "qo'tir", "qassob", "murdor",
    "la'nat", "la'nati", "jallod", "jinni", "devona", "telba",
    "qancha", "uvol", "yirtqich", "past", "razil", "tuban",
    "sharmsiz", "beadab", "benomus", "beor", "beuyat",
    "kalvak", "kaltak", "kaltabin", "qo'pol",

    # Ruscha (lotincha yozuvda)
    "blyad", "suka", "pizda", "huy", "ebat", "ebal", "eblan",
    "pidor", "govno", "dermo", "idiot", "debil", "durак",
    "murak", "blyat", "zaebal", "nahuy", "ублюдок", "мразь",

    # Inglizcha
    "fuck", "shit", "bitch", "asshole", "bastard", "damn",
    "crap", "idiot", "stupid", "moron", "dumbass", "loser",
    "dickhead", "faggot", "retard",
]


def has_bad_word(text: str) -> str | None:
    """
    Matnda odobsiz so'z bor-yo'qligini tekshiradi.
    Topilsa — o'sha so'zni qaytaradi, topilmasa — None.
    """
    if not text:
        return None

    text_lower = text.lower()

    for word in BAD_WORDS:
        if word.lower() in text_lower:
            return word

    return None
