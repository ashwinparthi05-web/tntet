"""
TNTET Paper 2 - Tamil Question Bank (Samacheer Kalvi Classes 6-10)
Covers:
1. Ezhuththu Ilakkanam (எழுத்திலக்கணம்)
2. Sol Ilakkanam (சொல்லிலக்கணம்)
3. Porul, Yaappu & Ani Ilakkanam (பொருள், யாப்பு, அணி இலக்கணம்)
4. Sangam, Thirukkural, Kaappiyam & Sitrilakkiyam (செவ்வியல் & பக்தி இலக்கியம்)
5. Modern Literature & Tamil Scholars (தற்கால இலக்கியம் & தமிழ் அறிஞர்கள்)
6. Tamil Pedagogy (தமிழ் கற்பித்தல் முறைகள்)
"""

from banks.common import make_mcq


def _build_section(rows: list[tuple]) -> list[dict]:
    """Convert compact question tuples into schema-compliant MCQ dicts."""
    out = []
    for row in rows:
        (
            chapter,
            tag,
            q_en,
            q_ta,
            c_en,
            c_ta,
            distractors,
            exp_en,
            exp_ta,
        ) = row
        out.append(
            make_mcq(
                subject="Tamil",
                chapter=chapter,
                anticipated_tag=tag,
                q_en=q_en,
                q_ta=q_ta,
                correct_en=c_en,
                correct_ta=c_ta,
                distractors=distractors,
                exp_en=exp_en,
                exp_ta=exp_ta,
            )
        )
    return out


# ============================================================================
# SECTION 1: EZHUTHTHU ILAKKANAM (எழுத்திலக்கணம்) - 50 Questions
# ============================================================================
def _ezhuththu_questions() -> list[dict]:
    c6_1 = "Ezhuththu Ilakkanam (தமிழ் எழுத்துகளின் வகை தொகை)"
    t6_1 = "Samacheer Kalvi Class 6 Tamil - Iyal 1: தமிழ் எழுத்துகளின் வகை தொகை"
    c6_2 = "Muthal & Saarpu Ezhuththukkal (முதலெழுத்தும் சார்பெழுத்தும்)"
    t6_2 = "Samacheer Kalvi Class 6 Tamil - Iyal 2: முதலெழுத்தும் சார்பெழுத்தும்"
    c6_3 = "Mozhimuthal & Mozhiyiruthi (மொழிமுதல், இறுதி எழுத்துகள்)"
    t6_3 = "Samacheer Kalvi Class 6 Tamil - Iyal 3: மொழிமுதல், இறுதி எழுத்துகள்"
    c6_5 = "Mayangoligal (மயங்கொலிகள்)"
    t6_5 = "Samacheer Kalvi Class 6 Tamil - Iyal 5: மயங்கொலிகள்"
    c7_1 = "Kutriyalugaram & Kutriyaligaram (குற்றியலுகரம், குற்றியலிகரம்)"
    t7_1 = "Samacheer Kalvi Class 7 Tamil - Iyal 1: குற்றியலுகரம், குற்றியலிகரம்"
    c7_2 = "Naalvagai Kurukkangal (நால்வகைக் குறுக்கங்கள்)"
    t7_2 = "Samacheer Kalvi Class 7 Tamil - Iyal 2: நால்வகைக் குறுக்கங்கள்"
    c8_1 = "Ezhuththukalin Pirappu (எழுத்துகளின் பிறப்பு)"
    t8_1 = "Samacheer Kalvi Class 8 Tamil - Iyal 1: எழுத்துகளின் பிறப்பு"
    c10_1 = "Ezhuththu & Sol (எழுத்து, சொல்)"
    t10_1 = "Samacheer Kalvi Class 10 Tamil - Iyal 1: எழுத்து, சொல்"

    rows = [
        (
            c6_1, t6_1,
            "What is the total number of letters in the Tamil alphabet?",
            "தமிழ் எழுத்துகளின் மொத்த எண்ணிக்கை எத்தனை?",
            "247", "247",
            [("216", "216"), ("246", "246"), ("248", "248")],
            "Tamil has 12 Uyir (vowels), 18 Mei (consonants), 216 Uyirmei (compound), and 1 Aaytham, totaling 247 letters.",
            "தமிழில் உயிர் 12, மெய் 18, உயிர்மெய் 216, ஆய்தம் 1 என மொத்தம் 247 எழுத்துகள் உள்ளன."
        ),
        (
            c6_1, t6_1,
            "How many short vowels (Kuril) and long vowels (Nedil) are there in Tamil Uyir letters?",
            "தமிழ் உயிரெழுத்துகளில் குறில் மற்றும் நெடில் எழுத்துகளின் எண்ணிக்கை முறையே எத்தனை?",
            "5 short and 7 long", "குறில் 5, நெடில் 7",
            [("6 short and 6 long", "குறில் 6, நெடில் 6"), ("7 short and 5 long", "குறில் 7, நெடில் 5"), ("4 short and 8 long", "குறில் 4, நெடில் 8")],
            "The 5 short vowels (Kuril) are அ, இ, உ, எ, ஒ and the 7 long vowels (Nedil) are ஆ, ஈ, ஊ, ஏ, ஐ, ஓ, ஔ.",
            "உயிர்க்குறில் 5 (அ, இ, உ, எ, ஒ) மற்றும் உயிர்நெடில் 7 (ஆ, ஈ, ஊ, ஏ, ஐ, ஓ, ஔ) ஆகும்."
        ),
        (
            c6_1, t6_1,
            "What is the Maathirai (duration) of a short vowel (Kuril) and a long vowel (Nedil)?",
            "குறில் எழுத்து மற்றும் நெடில் எழுத்தின் மாத்திரை அளவுகள் முறையே யாவை?",
            "1 Maathirai and 2 Maathirai", "1 மாத்திரை மற்றும் 2 மாத்திரை",
            [("1/2 Maathirai and 1 Maathirai", "அரை மாத்திரை மற்றும் 1 மாத்திரை"), ("2 Maathirai and 3 Maathirai", "2 மாத்திரை மற்றும் 3 மாத்திரை"), ("1 Maathirai and 1.5 Maathirai", "1 மாத்திரை மற்றும் ஒன்றரை மாத்திரை")],
            "A Kuril letter takes 1 Maathirai (time of one wink/snap) and a Nedil letter takes 2 Maathirai.",
            "குறில் எழுத்தை ஒலிக்க ஆகும் கால அளவு 1 மாத்திரை; நெடில் எழுத்தை ஒலிக்க ஆகும் கால அளவு 2 மாத்திரை."
        ),
        (
            c6_1, t6_1,
            "What is the normal Maathirai duration of a Mei (consonant) letter and the Aaytham letter (ஃ)?",
            "மெய்யெழுத்து மற்றும் ஆய்த எழுத்தின் இயல்பான மாத்திரை அளவு என்ன?",
            "1/2 Maathirai", "அரை மாத்திரை",
            [("1 Maathirai", "ஒரு மாத்திரை"), ("1/4 Maathirai", "கால் மாத்திரை"), ("2 Maathirai", "இரண்டு மாத்திரை")],
            "Both Mei (consonants) and Aaytham (ஃ) normally have a duration of half (1/2) a Maathirai.",
            "மெய்யெழுத்துக்கும் ஆய்த எழுத்துக்கும் இயல்பான ஒலிக்கும் கால அளவு அரை (1/2) மாத்திரை ஆகும்."
        ),
        (
            c6_1, t6_1,
            "Which group of six consonants constitutes Vallinam (hard consonants) in Tamil?",
            "தமிழில் வல்லின மெய்யெழுத்துகள் ஆறும் எவை?",
            "க், ச், ட், த், ப், ற்", "க், ச், ட், த், ப், ற்",
            [("ங், ஞ், ண், ந், ம், ன்", "ங், ஞ், ண், ந், ம், ன்"), ("ய், ர், ல், வ், ழ், ள்", "ய், ர், ல், வ், ழ், ள்"), ("க், ங், ச், ஞ், ட், ண்", "க், ங், ச், ஞ், ட், ண்")],
            "Vallinam consists of the 6 hard consonants: க், ச், ட், த், ப், ற் (remembered as கசடதபற).",
            "க், ச், ட், த், ப், ற் ஆகிய ஆறும் வல்லின மெய்யெழுத்துகள் (கசடதபற) ஆகும்."
        ),
        (
            c6_1, t6_1,
            "Which group of consonants is called Mellinam (soft/nasal consonants)?",
            "மெல்லின மெய்யெழுத்துகள் எனப்படுபவை எவை?",
            "ங், ஞ், ண், ந், ம், ன்", "ங், ஞ், ண், ந், ம், ன்",
            [("க், ச், ட், த், ப், ற்", "க், ச், ட், த், ப், ற்"), ("ய், ர், ல், வ், ழ், ள்", "ய், ர், ல், வ், ழ், ள்"), ("அ, இ, உ, எ, ஒ, ஃ", "அ, இ, உ, எ, ஒ, ஃ")],
            "Mellinam consists of the 6 nasal/soft consonants: ங், ஞ், ண், ந், ம், ன் (ஞஙணநமன).",
            "ங், ஞ், ண், ந், ம், ன் ஆகிய ஆறும் மூக்கின் வழியே ஒலிக்கும் மெல்லின எழுத்துகள் ஆகும்."
        ),
        (
            c6_1, t6_1,
            "Which group of consonants is called Idaiyinam (medial consonants)?",
            "இடையின மெய்யெழுத்துகள் எவை?",
            "ய், ர், ல், வ், ழ், ள்", "ய், ர், ல், வ், ழ், ள்",
            [("க், ச், ட், த், ப், ற்", "க், ச், ட், த், ப், ற்"), ("ங், ஞ், ண், ந், ம், ன்", "ங், ஞ், ண், ந், ம், ன்"), ("ய், ர், ல், ற், ன், ள்", "ய், ர், ல், ற், ன், ள்")],
            "Idaiyinam consists of the 6 medial consonants: ய், ர், ல், வ், ழ், ள் (யரலவழள).",
            "ய், ர், ல், வ், ழ், ள் ஆகிய ஆறும் வன்மையாகவும் இல்லாமல் மென்மையாகவும் இல்லாமல் இடைப்பட்டு ஒலிக்கும் இடையின எழுத்துகள் ஆகும்."
        ),
        (
            c6_1, t6_1,
            "What is the total Maathirai count of the word 'கபிலர்' (Kabilar)?",
            "'கபிலர்' என்ற சொல்லின் மொத்த மாத்திரை அளவு எத்தனை?",
            "3.5 Maathirai", "மூன்றரை மாத்திரை",
            [("4 Maathirai", "நான்கு மாத்திரை"), ("3 Maathirai", "மூன்று மாத்திரை"), ("4.5 Maathirai", "நான்கரை மாத்திரை")],
            "க(1) + பி(1) + ல(1) + ர்(0.5) = 3.5 Maathirai.",
            "க (1) + பி (1) + ல (1) + ர் (1/2) = 3.5 (மூன்றரை) மாத்திரை ஆகும்."
        ),
        (
            c6_1, t6_1,
            "What is the total Maathirai count of the word 'தமிழ்' (Tamil)?",
            "'தமிழ்' என்ற சொல்லின் மொத்த மாத்திரை அளவு என்ன?",
            "2.5 Maathirai", "இரண்டரை மாத்திரை",
            [("3 Maathirai", "மூன்று மாத்திரை"), ("2 Maathirai", "இரண்டு மாத்திரை"), ("3.5 Maathirai", "மூன்றரை மாத்திரை")],
            "த(1) + மி(1) + ழ்(0.5) = 2.5 Maathirai.",
            "த (1) + மி (1) + ழ் (1/2) = 2.5 (இரண்டரை) மாத்திரை ஆகும்."
        ),
        (
            c6_2, t6_2,
            "How many Muthalezhuththukkal (Primary letters) are there in Tamil?",
            "தமிழில் முதலெழுத்துகள் மொத்தம் எத்தனை?",
            "30 (12 Uyir + 18 Mei)", "30 (உயிர் 12 + மெய் 18)",
            [("12 (Uyir only)", "12 (உயிர் மட்டும்)"), ("18 (Mei only)", "18 (மெய் மட்டும்)"), ("31 (Uyir + Mei + Aaytham)", "31 (உயிர் + மெய் + ஆய்தம்)")],
            "The 12 vowels (Uyir) and 18 consonants (Mei) together form the 30 primary letters (Muthalezhuththukkal).",
            "உயிரெழுத்துகள் 12-உம் மெய்யெழுத்துகள் 18-உம் ஆகிய 30 எழுத்துகளும் முதலெழுத்துகள் எனப்படும்."
        ),
        (
            c6_2, t6_2,
            "How many types of Saarpezhuththukkal (Dependent letters) are classified in Tamil grammar?",
            "தமிழ் இலக்கணத்தில் சார்பெழுத்துகள் எத்தனை வகைப்படும்?",
            "10 types", "10 வகைப்படும்",
            [("8 types", "8 வகைப்படும்"), ("6 types", "6 வகைப்படும்"), ("12 types", "12 வகைப்படும்")],
            "Saarpezhuththukkal are of 10 types: Uyirmei, Aaytham, Uyiralapedai, Otralapedai, Kutriyaligaram, Kutriyalugaram, Aigaara Kurukkam, Augaara Kurukkam, Magara Kurukkam, and Aaytha Kurukkam.",
            "உயிர்மெய், ஆய்தம், உயிரளபெடை, ஒற்றளபெடை, குற்றியலிகரம், குற்றியலுகரம், ஐகாரக்குறுக்கம், ஔகாரக்குறுக்கம், மகரக்குறுக்கம், ஆய்தக்குறுக்கம் எனச் சார்பெழுத்துகள் 10 வகைப்படும்."
        ),
        (
            c6_2, t6_2,
            "How many Uyirmei Kuril (short compound) and Uyirmei Nedil (long compound) letters exist in Tamil?",
            "உயிர்மெய்க் குறில் மற்றும் உயிர்மெய் நெடில் எழுத்துகளின் எண்ணிக்கை முறையே எத்தனை?",
            "90 short and 126 long", "உயிர்மெய்க் குறில் 90, உயிர்மெய் நெடில் 126",
            [("108 short and 108 long", "குறில் 108, நெடில் 108"), ("126 short and 90 long", "குறில் 126, நெடில் 90"), ("72 short and 144 long", "குறில் 72, நெடில் 144")],
            "18 Mei x 5 Kuril = 90 Uyirmei Kuril; 18 Mei x 7 Nedil = 126 Uyirmei Nedil (Total = 216).",
            "18 மெய் x 5 குறில் = 90 உயிர்மெய்க் குறில்; 18 மெய் x 7 நெடில் = 126 உயிர்மெய் நெடில் (மொத்தம் 216)."
        ),
        (
            c6_2, t6_2,
            "Which of the following is NOT an alternative name for Aaytham (ஃ)?",
            "பின்வருவனவற்றுள் ஆய்த எழுத்தின் வேறு பெயர் அல்லாதது எது?",
            "Idaiyezhuththu", "இடையெழுத்து",
            [("Muppaarpulli", "முப்பாற்புள்ளி"), ("Thaninilai", "தனிநிலை"), ("Agkenam", "அஃகேனம்")],
            "Aaytham is called Muppaarpulli, Thaninilai, and Agkenam (also Pulli, Ottru). It is not called Idaiyezhuththu.",
            "ஆய்த எழுத்து முப்பாற்புள்ளி, தனிநிலை, அஃகேனம் எனப்படும்; இடையெழுத்து என்பது இதன் பெயர் அல்ல."
        ),
        (
            c6_2, t6_2,
            "Where does the Aaytham letter (ஃ) always occur in a Tamil word?",
            "ஆய்த எழுத்து சொல்லின் எப்பகுதியில் மட்டுமே வரும்?",
            "In the middle, between a short vowel and a Vallinam Uyirmei", "சொல்லின் இடையில், தனிக்குறிலுக்கும் வல்லின உயிர்மெய்க்கும் இடையில்",
            [("At the beginning of a word", "சொல்லின் முதலில் மட்டும்"), ("At the end of a word", "சொல்லின் இறுதியில் மட்டும்"), ("After a long vowel only", "நெடில் எழுத்திற்குப் பின் மட்டும்")],
            "Aaytham appears only in the middle of a word, preceded by a standalone short letter (Thanikuril) and followed by a Vallinam Uyirmei (e.g., அஃது, எஃகு).",
            "ஆய்த எழுத்து தனக்கு முன் ஒரு குறில் எழுத்தையும் தனக்குப் பின் ஒரு வல்லின உயிர்மெய் எழுத்தையும் பெற்றுச் சொல்லின் இடையில் மட்டுமே வரும்."
        ),
        (
            c6_3, t6_3,
            "How many letters can appear at the beginning of a pure Tamil word (Mozhimuthal Ezhuththukkal)?",
            "தமிழில் மொழிமுதல் எழுத்துகள் (சொல்லின் முதலில் வரும் எழுத்துகள்) மொத்தம் எத்தனை?",
            "22 letters", "22 எழுத்துகள்",
            [("24 letters", "24 எழுத்துகள்"), ("18 letters", "18 எழுத்துகள்"), ("30 letters", "30 எழுத்துகள்")],
            "All 12 Uyir letters and 10 Uyirmei series (க, ச, த, ந, ப, ம, வ, ய, ஞ, ங) = 22 letters can begin a Tamil word.",
            "உயிர் 12 + உயிர்மெய் வரிசை 10 (க, ச, த, ந, ப, ம, வ, ய, ஞ, ங) என மொத்தம் 22 எழுத்துகள் மொழிக்கு முதலில் வரும்."
        ),
        (
            c6_3, t6_3,
            "How many letters can appear at the end of a pure Tamil word (Mozhiyiruthi Ezhuththukkal)?",
            "தமிழில் மொழியிறுதி எழுத்துகள் மொத்தம் எத்தனை?",
            "24 letters", "24 எழுத்துகள்",
            [("22 letters", "22 எழுத்துகள்"), ("20 letters", "20 எழுத்துகள்"), ("26 letters", "26 எழுத்துகள்")],
            "12 Uyir (as Uyirmei), 11 Mei (ஞ், ண், ந், ம், ன், ய், ர், ல், வ், ழ், ள்), and 1 Kutriyalugaram = 24 Mozhiyiruthi letters.",
            "உயிர் 12, மெய் 11 (ஞ், ண், ந், ம், ன், ய், ர், ல், வ், ழ், ள்), குற்றியலுகரம் 1 என மொத்தம் 24 எழுத்துகள் மொழி இறுதியில் வரும்."
        ),
        (
            c6_3, t6_3,
            "Which of the following consonants NEVER appears at the end of a pure Tamil word?",
            "பின்வரும் மெய்யெழுத்துகளில் சொல்லின் இறுதியில் வராத எழுத்து எது?",
            "ங் (and all 6 Vallinam Mei)", "ங் (மற்றும் 6 வல்லின மெய்கள்)",
            [("ன்", "ன்"), ("ழ்", "ழ்"), ("ள்", "ள்")],
            "None of the 6 Vallinam Mei (க், ச், ட், த், ப், ற்) nor ங் can end a pure Tamil word.",
            "வல்லின மெய்கள் ஆறும் (க், ச், ட், த், ப், ற்) மற்றும் 'ங்' ஆகிய 7 மெய்யெழுத்துகளும் சொல்லின் இறுதியில் வாரா."
        ),
        (
            c6_3, t6_3,
            "Which three letters are known as Suttezhuththukkal (Demonstrative letters) in Tamil?",
            "தமிழில் சுட்டெழுத்துகள் எனப்படுபவை எவை?",
            "அ, இ, உ", "அ, இ, உ",
            [("எ, யா, ஆ", "எ, யா, ஆ"), ("அ, ஆ, இ", "அ, ஆ, இ"), ("ஓ, ஏ, ஆ", "ஓ, ஏ, ஆ")],
            "அ, இ, உ are the three Suttezhuththukkal (demonstrative letters), though 'உ' is archaic in modern Tamil.",
            "ஒன்றைச் சுட்டிக்காட்ட வரும் அ, இ, உ ஆகிய மூன்றும் சுட்டெழுத்துகள் ஆகும்."
        ),
        (
            c6_3, t6_3,
            "Which five letters are Vinaa Ezhuththukkal (Interrogative letters) in Tamil?",
            "தமிழில் வினா எழுத்துகள் ஐந்தும் எவை?",
            "எ, யா, ஆ, ஓ, ஏ", "எ, யா, ஆ, ஓ, ஏ",
            [("அ, இ, உ, எ, ஒ", "அ, இ, உ, எ, ஒ"), ("எ, ஏ, ஐ, ஒ, ஓ", "எ, ஏ, ஐ, ஒ, ஓ"), ("யா, ஆ, ஈ, ஊ, ஏ", "யா, ஆ, ஈ, ஊ, ஏ")],
            "எ, யா occur at the start; ஆ, ஓ occur at the end; ஏ occurs at both start and end of a word.",
            "எ, யா (மொழிமுதல்), ஆ, ஓ (மொழியிறுதி), ஏ (மொழிமுதல் மற்றும் இறுதி) ஆகிய ஐந்தும் வினா எழுத்துகள் ஆகும்."
        ),
        (
            c6_3, t6_3,
            "In the word 'அவன்' (Avan), what type of Suttu (demonstrative) is 'அ'?",
            "'அவன்' என்ற சொல்லில் உள்ள 'அ' எவ்வகைச் சுட்டு ஆகும்?",
            "Agachuttu (Internal demonstrative)", "அகச்சுட்டு",
            [("Purachuttu (External demonstrative)", "புறச்சுட்டு"), ("Anmaichuttu (Proximal)", "அண்மைச்சுட்டு"), ("Suttu Thiribu", "சுட்டுத்திரிபு")],
            "Removing 'அ' from 'அவன்' leaves 'வன்' which has no independent meaning, so it is Agachuttu (internal demonstrative).",
            "'அவன்' என்பதில் 'அ' என்ற சுட்டெழுத்தை நீக்கினால் பொருள் தராது; எனவே இது அகச்சுட்டு ஆகும்."
        ),
        (
            c6_5, t6_5,
            "How many Mayangoli (confusable/near-homophonous consonant) letters are taught in Samacheer Kalvi Class 6?",
            "தமிழில் மயங்கொலி எழுத்துகள் மொத்தம் எத்தனை?",
            "8 letters (ண, ன, ந, ல, ள, ழ, ர, ற)", "8 எழுத்துகள் (ண, ன, ந, ல, ள, ழ, ர, ற)",
            [("6 letters", "6 எழுத்துகள்"), ("10 letters", "10 எழுத்துகள்"), ("4 letters", "4 எழுத்துகள்")],
            "The 8 Mayangoli letters are ண, ன, ந (nasals), ல, ள, ழ (laterals/approximant), and ர, ற (rhotics).",
            "ண, ன, ந, ல, ள, ழ, ர, ற ஆகிய எட்டும் உச்சரிப்பில் சிறிதளவு வேறுபாடு கொண்ட மயங்கொலி எழுத்துகள் ஆகும்."
        ),
        (
            c6_5, t6_5,
            "What are the respective meanings of the Mayangoli pair 'வனம்' (Vanam) and 'வணம்' (Vanam)?",
            "'வனம்', 'வணம்' ஆகிய மயங்கொலிச் சொற்களின் சரியான பொருள்கள் முறையே எவை?",
            "Forest and Colour/Form", "காடு மற்றும் நிறம்/வடிவம்",
            [("Sky and Forest", "வானம் மற்றும் காடு"), ("Water and Wind", "நீர் மற்றும் காற்று"), ("Strength and Beauty", "வலிமை மற்றும் அழகு")],
            "வனம் means forest (காடு); வணம் means colour/appearance (நிறம்/வண்ணம்).",
            "'வனம்' என்றால் காடு; 'வணம்' என்றால் நிறம் அல்லது வடிவம் என்று பொருள்."
        ),
        (
            c6_5, t6_5,
            "Choose the correct meanings for 'இலை', 'இளை', 'இழை'.",
            "'இலை', 'இளை', 'இழை' ஆகிய சொற்களின் சரியான பொருள் வரிசை எது?",
            "Leaf, Become thin, Thread", "செடியின் இலை, மெலிந்து போதல், நூல் இழை",
            [("Thread, Leaf, Become thin", "நூல் இழை, செடியின் இலை, மெலிதல்"), ("Become thin, Thread, Leaf", "மெலிதல், நூல் இழை, இலை"), ("Leaf, Thread, Youth", "இலை, நூல், இளமை")],
            "இலை = leaf, இளை = become lean/thin, இழை = thread/strand.",
            "இலை - செடியின் இலை; இளை - மெலிந்து போதல்; இழை - நூல் இழை."
        ),
        (
            c6_5, t6_5,
            "What are the respective meanings of 'ஏரி' (Eri) and 'ஏறி' (Eri)?",
            "'ஏரி', 'ஏறி' ஆகிய சொற்களின் பொருள்கள் முறையே எவை?",
            "Lake and Having climbed", "நீர்நிலை (குளம்/ஏரி) மற்றும் மேலே ஏறி",
            [("Having climbed and Lake", "மேலே ஏறி மற்றும் நீர்நிலை"), ("River and Mountain", "ஆறு மற்றும் மலை"), ("Fire and Water", "நெருப்பு மற்றும் நீர்")],
            "ஏரி (இடையின ர) means lake/reservoir; ஏறி (வல்லின ற) means having climbed.",
            "'ஏரி' என்பது பெரிய நீர்நிலையைக் குறிக்கும்; 'ஏறி' என்பது மேலே ஏறிச் செல்லுதலைக் குறிக்கும்."
        ),
        (
            c6_5, t6_5,
            "What are the respective meanings of 'கரை' and 'கறை'?",
            "'கரை', 'கறை' ஆகிய சொற்களின் சரியான பொருள்கள் முறையே யாவை?",
            "Bank/Shore and Stain", "ஆற்றின் கரை மற்றும் அழுக்கு/மாசு",
            [("Stain and Shore", "அழுக்கு மற்றும் கரை"), ("Sound and Darkness", "ஒலி மற்றும் இருள்"), ("Melt and Cut", "உருகுதல் மற்றும் வெட்டுதல்")],
            "கரை means bank/shore (also to dissolve); கறை means stain/blemish.",
            "'கரை' என்றால் ஆற்றின் ஓரம் (கரை); 'கறை' என்றால் அழுக்கு அல்லது மாசு."
        ),
        (
            c6_5, t6_5,
            "Which letter is unique to Tamil among the Mayangoli letters and is called 'Sirappu Zhagaram'?",
            "மயங்கொலி எழுத்துகளில் தமிழுக்கே சிறப்பான எழுத்து எது?",
            "ழ (Zhagaram)", "ழ (சிறப்பு ழகரம்)",
            [("ள (Podhu Lagaram)", "ள (பொது ளகரம்)"), ("ல (Vagari Lagaram)", "ல (வகர லகரம்)"), ("ண (Dannaagaram)", "ண (டண்ணகரம்)")],
            "'ழ' is called Sirappu Zhagaram (தமிழுக்கே உரிய சிறப்பு எழுத்து).",
            "'ழ' என்பது தமிழுக்கே உரிய சிறப்பு ழகரம் ஆகும்."
        ),
        (
            c7_1, t7_1,
            "What is the Maathirai duration of Kutriyalugaram (shortened 'u')?",
            "குற்றியலுகரத்தின் மாத்திரை அளவு எவ்வளவு?",
            "1/2 Maathirai", "அரை மாத்திரை",
            [("1 Maathirai", "ஒரு மாத்திரை"), ("1/4 Maathirai", "கால் மாத்திரை"), ("1.5 Maathirai", "ஒன்றரை மாத்திரை")],
            "When கு, சு, டு, து, பு, று occur at the end of a word (except after a standalone short letter), 'u' reduces from 1 to 1/2 Maathirai.",
            "கு, சு, டு, து, பு, று ஆகிய ஆறு வல்லின உகரங்களும் சொல்லின் இறுதியில் வரும்போது ஒரு மாத்திரையிலிருந்து குறைந்து அரை மாத்திரையாக ஒலிக்கும்."
        ),
        (
            c7_1, t7_1,
            "How many types of Kutriyalugaram exist based on the preceding letter?",
            "தனக்கு முன் உள்ள எழுத்தைக் கொண்டு குற்றியலுகரம் எத்தனை வகைப்படும்?",
            "6 types", "6 வகைப்படும்",
            [("4 types", "4 வகைப்படும்"), ("5 types", "5 வகைப்படும்"), ("8 types", "8 வகைப்படும்")],
            "The 6 types are Nedil-thodar, Aaytha-thodar, Uyir-thodar, Van-thodar, Men-thodar, and Idai-thodar Kutriyalugaram.",
            "நெடில்தொடர், ஆய்தத்தொடர், உயிர்த்தொடர், வன்தொடர், மென்தொடர், இடைத்தொடர் எனக் குற்றியலுகரம் 6 வகைப்படும்."
        ),
        (
            c7_1, t7_1,
            "Identify the type of Kutriyalugaram in the word 'பாகு' (Paagu).",
            "'பாகு' என்பது எவ்வகைக் குற்றியலுகரம்?",
            "Nedil-thodar Kutriyalugaram", "நெடில்தொடர் குற்றியலுகரம்",
            [("Uyir-thodar Kutriyalugaram", "உயிர்த்தொடர் குற்றியலுகரம்"), ("Van-thodar Kutriyalugaram", "வன்தொடர் குற்றியலுகரம்"), ("Idai-thodar Kutriyalugaram", "இடைத்தொடர் குற்றியலுகரம்")],
            "A two-letter word starting with a single long syllable (Nedil) followed by a Vallinam-u (கு) is Nedil-thodar Kutriyalugaram.",
            "தனி நெடிலைத் தொடர்ந்து குற்றியலுகரம் வருவது நெடில்தொடர் குற்றியலுகரம் (எ.கா: பாகு, மாசு, காடு). இது ஈரெழுத்துச் சொல்லாக மட்டுமே வரும்."
        ),
        (
            c7_1, t7_1,
            "Identify the type of Kutriyalugaram in the word 'எஃகு' (Ehgu).",
            "'எஃகு' என்பது எவ்வகைக் குற்றியலுகரம்?",
            "Aaytha-thodar Kutriyalugaram", "ஆய்தத்தொடர் குற்றியலுகரம்",
            [("Van-thodar Kutriyalugaram", "வன்தொடர் குற்றியலுகரம்"), ("Men-thodar Kutriyalugaram", "மென்தொடர் குற்றியலுகரம்"), ("Nedil-thodar Kutriyalugaram", "நெடில்தொடர் குற்றியலுகரம்")],
            "Because the Vallinam-u 'கு' is preceded by Aaytham (ஃ), it is Aaytha-thodar Kutriyalugaram.",
            "ஆய்த எழுத்தைத் தொடர்ந்து வரும் குற்றியலுகரம் ஆய்தத்தொடர் குற்றியலுகரம் (எ.கா: எஃகு, அஃது)."
        ),
        (
            c7_1, t7_1,
            "Identify the type of Kutriyalugaram in the word 'அரசு' (Arasu).",
            "'அரசு' என்பது எவ்வகைக் குற்றியலுகரம்?",
            "Uyir-thodar Kutriyalugaram", "உயிர்த்தொடர் குற்றியலுகரம்",
            [("Idai-thodar Kutriyalugaram", "இடைத்தொடர் குற்றியலுகரம்"), ("Nedil-thodar Kutriyalugaram", "நெடில்தொடர் குற்றியலுகரம்"), ("Van-thodar Kutriyalugaram", "வன்தொடர் குற்றியலுகரம்")],
            "In அரசு, 'ர' = ர் + அ (vowel அ immediately precedes சு), making it Uyir-thodar Kutriyalugaram.",
            "'அரசு' என்பதில் 'ர' = ர் + அ; உயிரெழுத்தைத் தொடர்ந்து 'சு' வருவதால் இது உயிர்த்தொடர் குற்றியலுகரம் ஆகும்."
        ),
        (
            c7_1, t7_1,
            "Identify the type of Kutriyalugaram in the word 'பாக்கு' (Paakku).",
            "'பாக்கு' என்பது எவ்வகைக் குற்றியலுகரம்?",
            "Van-thodar Kutriyalugaram", "வன்தொடர் குற்றியலுகரம்",
            [("Nedil-thodar Kutriyalugaram", "நெடில்தொடர் குற்றியலுகரம்"), ("Men-thodar Kutriyalugaram", "மென்தொடர் குற்றியலுகரம்"), ("Idai-thodar Kutriyalugaram", "இடைத்தொடர் குற்றியலுகரம்")],
            "'கு' is preceded by the Vallinam consonant 'க்', so it is Van-thodar Kutriyalugaram.",
            "வல்லின மெய்யெழுத்தைத் (க்) தொடர்ந்து குற்றியலுகரம் வருவதால் இது வன்தொடர் குற்றியலுகரம்."
        ),
        (
            c7_1, t7_1,
            "Identify the type of Kutriyalugaram in the word 'பஞ்சு' (Panju).",
            "'பஞ்சு' என்பது எவ்வகைக் குற்றியலுகரம்?",
            "Men-thodar Kutriyalugaram", "மென்தொடர் குற்றியலுகரம்",
            [("Van-thodar Kutriyalugaram", "வன்தொடர் குற்றியலுகரம்"), ("Idai-thodar Kutriyalugaram", "இடைத்தொடர் குற்றியலுகரம்"), ("Uyir-thodar Kutriyalugaram", "உயிர்த்தொடர் குற்றியலுகரம்")],
            "'சு' is preceded by the Mellinam consonant 'ஞ்', making it Men-thodar Kutriyalugaram.",
            "மெல்லின மெய்யெழுத்தைத் (ஞ்) தொடர்ந்து குற்றியலுகரம் வருவதால் இது மென்தொடர் குற்றியலுகரம்."
        ),
        (
            c7_1, t7_1,
            "Identify the type of Kutriyalugaram in the word 'சால்பு' (Saalbu).",
            "'சால்பு' என்பது எவ்வகைக் குற்றியலுகரம்?",
            "Idai-thodar Kutriyalugaram", "இடைத்தொடர் குற்றியலுகரம்",
            [("Van-thodar Kutriyalugaram", "வன்தொடர் குற்றியலுகரம்"), ("Men-thodar Kutriyalugaram", "மென்தொடர் குற்றியலுகரம்"), ("Nedil-thodar Kutriyalugaram", "நெடில்தொடர் குற்றியலுகரம்")],
            "'பு' is preceded by the Idaiyinam consonant 'ல்', so it is Idai-thodar Kutriyalugaram.",
            "இடையின மெய்யெழுத்தைத் (ல்) தொடர்ந்து குற்றியலுகரம் வருவதால் இது இடைத்தொடர் குற்றியலுகரம்."
        ),
        (
            c7_1, t7_1,
            "Which of the following is an example of Mutriyalugaram (full 'u', 1 Maathirai)?",
            "பின்வருவனவற்றுள் முற்றியலுகரச் சொல் எது?",
            "பசு (Pasu)", "பசு",
            [("காசு (Kaasu)", "காசு"), ("எஃகு (Ehgu)", "எஃகு"), ("பத்து (Paththu)", "பத்து")],
            "In 'பசு', a standalone short syllable (தனிக்குறில் 'ப') precedes 'சு', so it retains its full 1 Maathirai (Mutriyalugaram).",
            "தனிக்குறில் எழுத்தை அடுத்து வரும் வல்லின உகரம் ஒரு மாத்திரை அளவில் முழுமையாக ஒலிக்கும் (எ.கா: பசு, புகு, அடு). இது முற்றியலுகரம்."
        ),
        (
            c7_1, t7_1,
            "Which word illustrates Kutriyaligaram (shortened 'i' of 1/2 Maathirai)?",
            "பின்வருவனவற்றுள் குற்றியலிகரத்திற்குச் சரியான எடுத்துக்காட்டு எது?",
            "கேண்மியா (Kenmiyaa) / வரகியாது", "கேண்மியா / வரகியாது",
            [("தமிழ் (Tamil)", "தமிழ்"), ("கவிதை (Kavithai)", "கவிதை"), ("இனிமை (Inimai)", "இனிமை")],
            "Kutriyaligaram occurs in two places: (1) Kutriyalugaram + word starting with 'ய' (வரகு + யாது = வரகியாது), and (2) the poetic expletive 'மியா' (கேள் + மியா = கேண்மியா).",
            "குற்றியலுகரத்தைத் தொடர்ந்து யகரம் வரும்போதும் (வரகு+யாது=வரகியாது), 'மியா' என்ற அசைச்சொல்லிலும் (கேண்மியா) குற்றியலிகரம் வரும்."
        ),
        (
            c7_2, t7_2,
            "How many Maathirai does Aigaara Kurukkam (shortened ஐ) take at the beginning, middle, and end of a word respectively?",
            "ஐகாரக் குறுக்கம் சொல்லின் முதல், இடை, இறுதி ஆகிய இடங்களில் முறையே எத்தனை மாத்திரை ஒலிக்கும்?",
            "1.5, 1, and 1 Maathirai", "ஒன்றரை, ஒரு, ஒரு மாத்திரை",
            [("2, 1.5, and 1 Maathirai", "இரண்டு, ஒன்றரை, ஒரு மாத்திரை"), ("1.5, 1.5, and 1 Maathirai", "ஒன்றரை, ஒன்றரை, ஒரு மாத்திரை"), ("1, 1, and 0.5 Maathirai", "ஒரு, ஒரு, அரை மாத்திரை")],
            "Standalone 'ஐ' has 2 Maathirai; in words like தையல் (initial) it takes 1.5, in சமையல் (medial) 1, and in கடலை (final) 1 Maathirai.",
            "ஐகாரம் தனித்து ஒலிக்கும்போது 2 மாத்திரை; சொல்லின் முதலில் 1.5 மாத்திரை, இடையிலும் இறுதியிலும் 1 மாத்திரையாகக் குறைந்து ஒலிக்கும்."
        ),
        (
            c7_2, t7_2,
            "Where in a word does Augaara Kurukkam (shortened ஔ) occur, and what is its reduced Maathirai?",
            "ஔகாரக் குறுக்கம் சொல்லின் எப்பகுதியில் மட்டுமே வரும்? அதன் மாத்திரை அளவு என்ன?",
            "Only at the beginning; 1.5 Maathirai", "சொல்லின் முதலில் மட்டும்; ஒன்றரை மாத்திரை",
            [("At beginning and end; 1 Maathirai", "முதல் மற்றும் இறுதியில்; 1 மாத்திரை"), ("In the middle only; 1 Maathirai", "இடையில் மட்டும்; 1 மாத்திரை"), ("At the end only; 0.5 Maathirai", "இறுதியில் மட்டும்; அரை மாத்திரை")],
            "ஔ never occurs medially or finally; at the start of a word (e.g., ஔவையார், வௌவால்) it reduces from 2 to 1.5 Maathirai.",
            "ஔகாரம் சொல்லின் முதலில் மட்டுமே வரும்; அப்போது 2 மாத்திரையிலிருந்து 1.5 மாத்திரையாகக் குறைந்து ஒலிக்கும்."
        ),
        (
            c7_2, t7_2,
            "What is the Maathirai duration of Magara Kurukkam (shortened ம்) and Aaytha Kurukkam (shortened ஃ)?",
            "மகரக் குறுக்கம் மற்றும் ஆய்தக் குறுக்கம் ஆகியவற்றின் மாத்திரை அளவு எவ்வளவு?",
            "1/4 Maathirai", "கால் (1/4) மாத்திரை",
            [("1/2 Maathirai", "அரை (1/2) மாத்திரை"), ("1 Maathirai", "ஒரு மாத்திரை"), ("1.5 Maathirai", "ஒன்றரை மாத்திரை")],
            "Both ம் and ஃ normally have 1/2 Maathirai, and reduce to 1/4 Maathirai when undergoing Kurukkam.",
            "மகர மெய்யும் ஆய்த எழுத்தும் இயல்பாக 1/2 மாத்திரை; குறுக்கமாக வரும்போது 1/4 (கால்) மாத்திரையாகக் குறையும்."
        ),
        (
            c7_2, t7_2,
            "Which pair of examples correctly demonstrates Magara Kurukkam?",
            "மகரக் குறுக்கத்திற்குச் சரியான எடுத்துக்காட்டு இணை எது?",
            "வலம் வந்தான், போன்ம்", "வலம் வந்தான், போன்ம்",
            [("கஃறீது, முஃடீது", "கஃறீது, முஃடீது"), ("வௌவால், ஔவையார்", "வௌவால், ஔவையார்"), ("வைகை, பறவை", "வைகை, பறவை")],
            "Magara Kurukkam occurs when 'ம்' is followed by 'வ்' (வலம் வந்தான்) or preceded by 'ண்'/'ன்' in poetry (போன்ம், மருண்ம்).",
            "'ம்' எழுத்தை அடுத்து 'வ்' வரும்போதும் (வலம் வந்தான்), செய்யுளில் ண்/ன் அடுத்து ம் வரும்போதும் (போன்ம்) மகரக்குறுக்கம் நிகழும்."
        ),
        (
            c7_2, t7_2,
            "Which word is an example of Aaytha Kurukkam?",
            "பின்வருவனவற்றுள் ஆய்தக் குறுக்கத்திற்கு எடுத்துக்காட்டு எது?",
            "கஃறீது (கல் + தீது)", "கஃறீது (கல் + தீது)",
            [("எஃகு", "எஃகு"), ("அஃது", "அஃது"), ("இஃது", "இஃது")],
            "When ல/ள + த combine into Aaytham (கல்+தீது = கஃறீது; முள்+தீது = முஃடீது), the resulting Aaytham takes 1/4 Maathirai.",
            "கல் + தீது = கஃறீது; முள் + தீது = முஃடீது எனப் புணர்ச்சியில் தோன்றும் ஆய்தம் கால் மாத்திரையாகக் குறுகும்."
        ),
        (
            c8_1, t8_1,
            "According to Tamil phonology (Ezhuththukalin Pirappu), from which anatomical place do all 12 Uyir (vowels) and Idaiyinam consonants originate?",
            "உயிரெழுத்துகள் 12-உம் இடையின மெய்கள் 6-உம் எங்கிருந்து பிறக்கின்றன (இடப்பிறப்பு)?",
            "Neck (Kazhuththu)", "கழுத்து",
            [("Chest (Maarbu)", "மார்பு"), ("Nose (Mookku)", "மூக்கு"), ("Head (Thalai)", "தலை")],
            "Uyir and Idaiyinam originate from the neck (கழுத்து); Vallinam from the chest (மார்பு); Mellinam from the nose (மூக்கு); Aaytham from the head (தலை).",
            "உயிர் மற்றும் இடையின எழுத்துகள் கழுத்தை இடமாகக் கொண்டு பிறக்கின்றன."
        ),
        (
            c8_1, t8_1,
            "From which place of articulation (Idappirappu) do Vallinam and Mellinam consonants originate respectively?",
            "வல்லின மெய்களும் மெல்லின மெய்களும் முறையே எவ்விடத்திலிருந்து பிறக்கின்றன?",
            "Chest (Maarbu) and Nose (Mookku)", "மார்பு மற்றும் மூக்கு",
            [("Neck and Head", "கழுத்து மற்றும் தலை"), ("Nose and Chest", "மூக்கு மற்றும் மார்பு"), ("Head and Neck", "தலை மற்றும் கழுத்து")],
            "Vallinam consonants originate in the chest (மார்பு) and Mellinam consonants originate in the nose (மூக்கு).",
            "வல்லின எழுத்துகள் மார்பையும், மெல்லின எழுத்துகள் மூக்கையும் இடமாகக் கொண்டு பிறக்கின்றன."
        ),
        (
            c8_1, t8_1,
            "From which anatomical place (Idappirappu) does the Aaytham letter (ஃ) originate?",
            "ஆய்த எழுத்து எவ்விடத்தைப் பிறப்பிடமாகக் கொண்டது?",
            "Head (Thalai)", "தலை",
            [("Chest (Maarbu)", "மார்பு"), ("Neck (Kazhuththu)", "கழுத்து"), ("Nose (Mookku)", "மூக்கு")],
            "Aaytham originates from the head (தலை) with the articulatory effort of opening the mouth.",
            "ஆய்த எழுத்து தலையை இடமாகக் கொண்டு வாயைத் திறக்கும் முயற்சியால் பிறக்கிறது."
        ),
        (
            c8_1, t8_1,
            "Which consonant is produced by the upper teeth touching the lower lip (மேல்வாய்ப்பல் கீழுதட்டைப் பொருந்துதல்)?",
            "மேல்வாய்ப்பல் கீழுதட்டைப் பொருந்துவதால் பிறக்கும் மெய்யெழுத்து எது?",
            "வ்", "வ்",
            [("ப், ம்", "ப், ம்"), ("த், ந்", "த், ந்"), ("ய்", "ய்")],
            "The labiodental consonant 'வ்' is produced by the upper teeth touching the lower lip.",
            "மேல்வாய்ப்பல் கீழுதட்டைப் பொருந்துவதால் 'வ்' என்னும் எழுத்து பிறக்கிறது."
        ),
        (
            c8_1, t8_1,
            "Which pair of consonants is produced by the upper and lower lips coming together (மேலிதழும் கீழிதழும் பொருந்துதல்)?",
            "மேலிதழும் கீழிதழும் பொருந்துவதால் பிறக்கும் மெய்யெழுத்துகள் எவை?",
            "ப், ம்", "ப், ம்",
            [("க், ங்", "க், ங்"), ("ச், ஞ்", "ச், ஞ்"), ("ட், ண்", "ட், ண்")],
            "The bilabial consonants ப் and ம் are produced by both lips touching each other.",
            "மேலிதழும் கீழிதழும் பொருந்துவதால் 'ப்', 'ம்' ஆகிய இரு மெய்யெழுத்துகளும் பிறக்கின்றன."
        ),
        (
            c10_1, t10_1,
            "How many types of Uyiralapedai (vowel elongation in poetry) are there?",
            "உயிரளபெடை எத்தனை வகைப்படும்?",
            "3 types (Seyyulisai, Innisai, Sollisai)", "3 வகைப்படும் (செய்யுளிசை, இன்னிசை, சொல்லிசை)",
            [("2 types", "2 வகைப்படும்"), ("4 types", "4 வகைப்படும்"), ("6 types", "6 வகைப்படும்")],
            "Uyiralapedai has 3 types: Seyyulisai (Isainirai), Innisai, and Sollisai Alapedai.",
            "செய்யுளிசை (இசைநிறை) அளபெடை, இன்னிசை அளபெடை, சொல்லிசை அளபெடை என உயிரளபெடை 3 வகைப்படும்."
        ),
        (
            c10_1, t10_1,
            "In the Thirukkural phrase 'கெடுப்பதூஉம் கெட்டார்க்கு', what type of Alapedai is 'கெடுப்பதூஉம்'?",
            "'கெடுப்பதூஉம்' என்பது எவ்வகை அளபெடை?",
            "Innisai Alapedai", "இன்னிசை அளபெடை",
            [("Seyyulisai Alapedai", "செய்யுளிசை அளபெடை"), ("Sollisai Alapedai", "சொல்லிசை அளபெடை"), ("Otralapedai", "ஒற்றளபெடை")],
            "When metre is not deficient yet a short vowel elongates for sweet euphony (e.g., கெடுப்பதூஉம்), it is Innisai Alapedai.",
            "செய்யுளில் ஓசை குறையாத இடத்திலும் இனிய ஓசைக்காகக் குறில் நெடிலாகி அளபெடுப்பது இன்னிசை அளபெடை (எ.கா: கெடுப்பதூஉம்)."
        ),
        (
            c10_1, t10_1,
            "In 'உரனசைஇ உள்ளம் துணையாக', what type of Alapedai is 'நசைஇ'?",
            "'நசைஇ' என்பது எவ்வகை அளபெடை?",
            "Sollisai Alapedai", "சொல்லிசை அளபெடை",
            [("Innisai Alapedai", "இன்னிசை அளபெடை"), ("Seyyulisai Alapedai", "செய்யுளிசை அளபெடை"), ("Otralapedai", "ஒற்றளபெடை")],
            "When a noun (நசை = desire) elongates with 'இ' to become a verbal participle (நசைஇ = desiring), it is Sollisai Alapedai.",
            "செய்யுளில் ஒரு பெயர்ச்சொல் எச்சச்சொல்லாகத் திரிந்து அளபெடுப்பது சொல்லிசை அளபெடை (நசை -> நசைஇ = விரும்பி)."
        ),
        (
            c10_1, t10_1,
            "How many letters (consonants + Aaytham) can elongate in Otralapedai?",
            "ஒற்றளபெடையில் அளபெடுக்கும் எழுத்துகள் மொத்தம் எத்தனை?",
            "11 letters (10 Mei + 1 Aaytham)", "11 எழுத்துகள் (10 மெய் + 1 ஆய்தம்)",
            [("10 letters", "10 எழுத்துகள்"), ("18 letters", "18 எழுத்துகள்"), ("7 letters", "7 எழுத்துகள்")],
            "The 10 consonants (ங், ஞ், ண், ந், ம், ன், வ், ய், ல், ள்) and Aaytham (ஃ) — 11 letters in total — can elongate in Otralapedai.",
            "ங், ஞ், ண், ந், ம், ன், வ், ய், ல், ள் ஆகிய 10 மெய்யெழுத்துகளும் ஆய்த எழுத்தும் (ஃ) ஆக 11 எழுத்துகள் ஒற்றளபெடையில் அளபெடுக்கும்."
        ),
    ]
    return _build_section(rows)


# ============================================================================
# SECTION 2: SOL ILAKKANAM (சொல்லிலக்கணம்) - 65 Questions
# ============================================================================
def _sol_questions() -> list[dict]:
    c6_7 = "Naalvagai Sorkal (நால்வகைச் சொற்கள்)"
    t6_7 = "Samacheer Kalvi Class 6 Tamil - Iyal 7: நால்வகைச் சொற்கள்"
    c7_4 = "Ilakkiya Vagai Sorkal (இலக்கிய வகைச் சொற்கள்)"
    t7_4 = "Samacheer Kalvi Class 7 Tamil - Iyal 4: இலக்கிய வகைச் சொற்கள்"
    c8_2 = "Vinai Mutru (வினைமுற்று)"
    t8_2 = "Samacheer Kalvi Class 8 Tamil - Iyal 2: வினைமுற்று"
    c8_3 = "Echcham (எச்சம்)"
    t8_3 = "Samacheer Kalvi Class 8 Tamil - Iyal 3: எச்சம்"
    c8_4 = "Vezhumai (வேற்றுமை)"
    t8_4 = "Samacheer Kalvi Class 8 Tamil - Iyal 4: வேற்றுமை"
    c8_5 = "Thogainilai & Thogaanilai (தொகைநிலை, தொகாநிலைத் தொடர்கள்)"
    t8_5 = "Samacheer Kalvi Class 8 Tamil - Iyal 5: தொகைநிலை, தொகாநிலைத் தொடர்கள்"
    c8_6 = "Punarchi (புணர்ச்சி)"
    t8_6 = "Samacheer Kalvi Class 8 Tamil - Iyal 6: புணர்ச்சி"
    c9_2 = "Thunai Vinaigal (துணை வினைகள்)"
    t9_2 = "Samacheer Kalvi Class 9 Tamil - Iyal 2: துணை வினைகள்"
    c9_3 = "Vallinam Migum Idangal (வல்லினம் மிகும் இடங்கள்)"
    t9_3 = "Samacheer Kalvi Class 9 Tamil - Iyal 3: வல்லினம் மிகும் இடங்கள்"
    c9_4 = "Vallinam Migaa Idangal (வல்லினம் மிகா இடங்கள்)"
    t9_4 = "Samacheer Kalvi Class 9 Tamil - Iyal 4: வல்லினம் மிகா இடங்கள்"
    c9_6 = "Punarchi Vidhigal (புணர்ச்சி விதிகள்)"
    t9_6 = "Samacheer Kalvi Class 9 Tamil - Iyal 6: புணர்ச்சி விதிகள்"
    c10_1 = "Ezhuththu & Sol (எழுத்து, சொல்)"
    t10_1 = "Samacheer Kalvi Class 10 Tamil - Iyal 1: எழுத்து, சொல்"
    c10_2 = "Thogainilai Thodargal (தொகைநிலைத் தொடர்கள்)"
    t10_2 = "Samacheer Kalvi Class 10 Tamil - Iyal 2: தொகைநிலைத் தொடர்கள்"
    c10_3 = "Thogaanilai Thodargal (தொகாநிலைத் தொடர்கள்)"
    t10_3 = "Samacheer Kalvi Class 10 Tamil - Iyal 3: தொகாநிலைத் தொடர்கள்"
    c10_4 = "Ilakkanam Podhu (இலக்கணம் பொது)"
    t10_4 = "Samacheer Kalvi Class 10 Tamil - Iyal 4: இலக்கணம் பொது"
    c10_5 = "Vinaa, Vidai & Porulkol (வினா, விடை, பொருள்கோள்)"
    t10_5 = "Samacheer Kalvi Class 10 Tamil - Iyal 5: வினா, விடை, பொருள்கோள்"

    rows = [
        (
            c6_7, t6_7,
            "What are the four grammatical classes of words (Ilakkana Vagai Sorkal) in Tamil?",
            "இலக்கண அடிப்படையில் தமிழ் சொற்கள் எத்தனை வகைப்படும்? அவை யாவை?",
            "4 types: Peyar, Vinai, Idai, Uri", "4 வகை: பெயர்ச்சொல், வினைச்சொல், இடைச்சொல், உரிச்சொல்",
            [("4 types: Iyar, Thiri, Thisai, Vada", "4 வகை: இயற்சொல், திரிசொல், திசைச்சொல், வடசொல்"), ("6 types: Porul, Idam, Kaalam, Sinia, Gunam, Thozhil", "6 வகை: பொருள், இடம், காலம், சினை, குணம், தொழில்"), ("3 types: Thani, Thodar, Podhu", "3 வகை: தனிமொழி, தொடர்மொழி, பொதுமொழி")],
            "Grammatically, Tamil words are divided into 4 classes: Peyarsol (noun), Vinaisol (verb), Idaisol (particle), and Urisol (qualifier).",
            "இலக்கண அடிப்படையில் சொற்கள் பெயர், வினை, இடை, உரி என நான்கு வகைப்படும்."
        ),
        (
            c6_7, t6_7,
            "In 'மாநகரம்' (Maanagaram) and 'சாலச் சிறந்தது' (Saalach Chiranthathu), what class of word are 'மா' and 'சால'?",
            "'மாநகரம்', 'சாலச் சிறந்தது' ஆகிய தொடர்களில் உள்ள 'மா', 'சால' என்பவை எவ்வகைச் சொற்கள்?",
            "Urisol (Qualifying word)", "உரிச்சொல்",
            [("Idaisol (Particle)", "இடைச்சொல்"), ("Peyarsol (Noun)", "பெயர்ச்சொல்"), ("Vinaisol (Verb)", "வினைச்சொல்")],
            "மா, சால, உறு, தவ, நனி, கூர், கழி are Urisorkal that intensify the quality of nouns or verbs.",
            "பெயர்ச்சொல், வினைச்சொல் ஆகியவற்றின் தன்மையை மிகுதிப்படுத்தி வரும் 'மா', 'சால' என்பவை உரிச்சொற்கள் ஆகும்."
        ),
        (
            c6_7, t6_7,
            "Which of the following is an example of Sinaippeyarchol (Part-of-a-whole noun)?",
            "பின்வருவனவற்றுள் சினைப்பெயருக்குச் சரியான எடுத்துக்காட்டு எது?",
            "கிளை (Branch) / கண் (Eye)", "கிளை / கண்",
            [("மரம் (Tree)", "மரம்"), ("பசுமை (Greenness)", "பசுமை"), ("படித்தல் (Reading)", "படித்தல்")],
            "Sinaippeyarchol denotes a part/organ of a whole (e.g., கண், கை, இலை, கிளை).",
            "பொருளின் உறுப்பைக் குறிக்கும் பெயர் சினைப்பெயர் எனப்படும் (எ.கா: கண், இலை, கிளை)."
        ),
        (
            c6_7, t6_7,
            "What type of noun is 'வளையல்' (Bangle)?",
            "'வளையல்' என்பது எவ்வகைப் பெயர்ச்சொல்?",
            "Kaarana Sirappuppeyar", "காரணச் சிறப்புப்பெயர்",
            [("Iduguri Podhuppeyar", "இடுகுறிப் பொதுப்பெயர்"), ("Iduguri Sirappuppeyar", "இடுகுறிச் சிறப்புப்பெயர்"), ("Kaarana Podhuppeyar", "காரணப் பொதுப்பெயர்")],
            "வளையல் is named for its circular/bent shape (காரணம்) and refers specifically to a bangle worn on the wrist (சிறப்பு).",
            "வளைந்திருத்தலால் (காரணம்) கைக்கு அணியும் குறிப்பிட்ட அணிகலனை மட்டுமே குறிப்பதால் 'வளையல்' காரணச் சிறப்புப்பெயர் ஆகும்."
        ),
        (
            c6_7, t6_7,
            "What type of noun is 'மண்' (Soil) or 'காடு' (Forest)?",
            "'மண்', 'காடு' ஆகியவை எவ்வகைப் பெயர்கள்?",
            "Iduguri Podhuppeyar", "இடுகுறிப் பொதுப்பெயர்",
            [("Iduguri Sirappuppeyar", "இடுகுறிச் சிறப்புப்பெயர்"), ("Kaarana Podhuppeyar", "காரணப் பொதுப்பெயர்"), ("Kaarana Sirappuppeyar", "காரணச் சிறப்புப்பெயர்")],
            "Named arbitrarily without a specific etymological reason and applied generally to all soil/forests: Iduguri Podhuppeyar.",
            "காரணம் கருதாமல் பொதுவாக இட்டு வழங்கிய பெயர் இடுகுறிப் பொதுப்பெயர் (எ.கா: மண், காடு, மரம்)."
        ),
        (
            c7_4, t7_4,
            "What are the four literary classes of words (Ilakkiya Vagai Sorkal) in Tamil?",
            "இலக்கிய வகைச் சொற்கள் நான்கும் எவை?",
            "Iyarsol, Thirisoll, Thisaisol, Vadasol", "இயற்சொல், திரிசொல், திசைச்சொல், வடசொல்",
            [("Peyar, Vinai, Idai, Uri", "பெயர், வினை, இடை, உரி"), ("Kuril, Nedil, Mei, Aaytham", "குறில், நெடில், மெய், ஆய்தம்"), ("Thani, Thodar, Podhu, Aagu", "தனி, தொடர், பொது, ஆகுபெயர்")],
            "Literary classification divides words into Iyarsol (common), Thirisoll (literary/poetic), Thisaisol (regional/borrowed), and Vadasol (Sanskrit loanwords).",
            "இலக்கிய வகையில் சொற்கள் இயற்சொல், திரிசொல், திசைச்சொல், வடசொல் என நான்கு வகைப்படும்."
        ),
        (
            c7_4, t7_4,
            "Words like 'வங்கூழ்' (wind) and 'அழுவம்' (sea), understood mainly by scholars, belong to which class?",
            "'வங்கூழ்', 'அழுவம்' போன்ற கற்றோர்க்கு மட்டுமே பொருள் விளங்கும் சொற்கள் எவ்வகைச் சொற்கள்?",
            "Thirisoll (Literary word)", "திரிசொல்",
            [("Iyarsol", "இயற்சொல்"), ("Thisaisol", "திசைச்சொல்"), ("Vadasol", "வடசொல்")],
            "Thirisoll are poetic/literary words understood mainly by educated scholars (e.g., வங்கூழ் = காற்று, அழுவம் = கடல்).",
            "கற்றோர்க்கு மட்டுமே விளங்கும் இலக்கியச் சொற்கள் திரிசொற்கள் எனப்படும் (எ.கா: வங்கூழ், அழுவம், எயிறு)."
        ),
        (
            c7_4, t7_4,
            "Words borrowed from neighboring regions/languages like 'சாவி', 'ஜன்னல்', 'பண்டிகை', 'கேணி' are classified as:",
            "'சாவி', 'ஜன்னல்', 'கேணி', 'பெற்றம்' போன்ற பிறமொழி/பிறவட்டாரச் சொற்கள் எவ்வகைச் சொற்கள்?",
            "Thisaisol", "திசைச்சொல்",
            [("Vadasol", "வடசொல்"), ("Iyarsol", "இயற்சொல்"), ("Thirisoll", "திரிசொல்")],
            "Words entering Tamil from other regions or non-Sanskrit languages are called Thisaisol.",
            "வடமொழி தவிரப் பிற மொழிகளிலிருந்தும் பிற திசைகளிலிருந்தும் தமிழில் கலந்து வழங்கும் சொற்கள் திசைச்சொற்கள்."
        ),
        (
            c7_4, t7_4,
            "In Vadasol, 'கமலம்' (Kamalam) is Tharsamam while 'லட்சுமி -> இலக்குமி' is called:",
            "வடசொல்லில் 'கமலம்' என்பது தற்சமம் எனில், 'லட்சுமி -> இலக்குமி' என்பது எவ்வாறு அழைக்கப்படும்?",
            "Tharpavam", "தற்பவம்",
            [("Tharsamam", "தற்சமம்"), ("Thirisoll", "திரிசொல்"), ("Thisaisol", "திசைச்சொல்")],
            "When a Sanskrit word is adapted to Tamil phonology/orthography (e.g., லட்சுமி -> இலக்குமி, விஷம் -> விடம்), it is Tharpavam.",
            "வடமொழி எழுத்துகளைத் தமிழ் எழுத்துகளாக மாற்றி எழுதுவது தற்பவம் எனப்படும் (எ.கா: லட்சுமி -> இலக்குமி)."
        ),
        (
            c8_2, t8_2,
            "Which of the following is a Kurippu Vinaimutru (Implicit finite verb that does NOT explicitly show tense)?",
            "பின்வருவனவற்றுள் காலத்தை வெளிப்படையாகக் காட்டாத குறிப்பு வினைமுற்று எது?",
            "பொன்னன் (Ponnan - he who has gold)", "பொன்னன்",
            [("படித்தான் (Read)", "படித்தான்"), ("எழுதுகிறாள் (Writes)", "எழுதுகிறாள்"), ("வருவான் (Will come)", "வருவான்")],
            "Kurippu Vinaimutru conveys the doer based on substance, place, time, part, quality, or action without an explicit tense marker (e.g., பொன்னன், கரியன்).",
            "பொருள், இடம், காலம், சினை, குணம், தொழில் ஆகியவற்றின் அடிப்படையில் தோன்றி காலத்தைக் குறிப்பாக உணர்த்துவது குறிப்பு வினைமுற்று (எ.கா: பொன்னன்)."
        ),
        (
            c8_2, t8_2,
            "Which suffix marks a Viyangol Vinaimutru (Optative verb used for blessing, cursing, requesting, or commanding)?",
            "வாழ்த்துதல், வைதல், விதித்தல், வேண்டல் ஆகிய பொருள்களில் வரும் வியங்கோள் வினைமுற்று விகுதிகள் எவை?",
            "க, இய, இயர், அல்", "க, இய, இயர், அல்",
            [("ஆன், ஆள், ஆர், து", "ஆன், ஆள், ஆர், து"), ("த், ட், ற், இன்", "த், ட், ற், இன்"), ("தல், அல், அம், ஐ", "தல், அல், அம், ஐ")],
            "Viyangol Vinaimutru takes suffixes க, இய, இயர், அல் (e.g., வாழ்க, வாழிய, வாழியர், வாரல்) and applies to all 3 persons, 2 numbers, and 2 Thinai.",
            "க, இய, இயர், அல் ஆகிய விகுதிகளைப் பெற்று இருதிணை, ஐம்பால், மூவிடத்திற்கும் பொதுவாக வருவது வியங்கோள் வினைமுற்று."
        ),
        (
            c8_2, t8_2,
            "How does an Eval Vinaimutru (Imperative) differ from a Viyangol Vinaimutru?",
            "ஏவல் வினைமுற்றிற்கும் வியங்கோள் வினைமுற்றிற்கும் உள்ள முக்கிய வேறுபாடு எது?",
            "Eval occurs only in 2nd person (Munnilai); Viyangol occurs in all 3 persons", "ஏவல் முன்னிலையில் மட்டும் வரும்; வியங்கோள் மூவிடத்திலும் வரும்",
            [("Eval has no singular/plural distinction", "ஏவலில் ஒருமை பன்மை வேறுபாடு இல்லை"), ("Viyangol occurs only in 1st person", "வியங்கோள் தன்மையில் மட்டும் வரும்"), ("Eval is used only for blessings", "ஏவல் வாழ்த்துதலுக்கு மட்டுமே பயன்படும்")],
            "Eval Vinaimutru (e.g., நட, எழுதுங்கள்) is restricted to 2nd person and distinguishes singular/plural; Viyangol works across all 3 persons.",
            "ஏவல் வினைமுற்று முன்னிலையில் மட்டும் வரும், ஒருமை பன்மை வேறுபாடு உண்டு; வியங்கோள் இருதிணை, ஐம்பால், மூவிடத்திற்கும் பொதுவானது."
        ),
        (
            c8_3, t8_3,
            "In 'படித்த மாணவன்' (The student who studied), what grammatical form is 'படித்த'?",
            "'படித்த மாணவன்' என்பதில் 'படித்த' என்பது எவ்வகை எச்சம்?",
            "Therilai Peyarechcham (Explicit adjectival participle)", "தெரிநிலைப் பெயரெச்சம்",
            [("Vinaiyechcham", "வினையெச்சம்"), ("Kurippu Peyarechcham", "குறிப்புப் பெயரெச்சம்"), ("Mutrechcham", "முற்றெச்சம்")],
            "'படித்த' shows past tense explicitly and completes its meaning with the noun 'மாணவன்', so it is Therilai Peyarechcham.",
            "காலத்தை வெளிப்படையாகக் காட்டிப் பெயர்ச்சொல்லைக் கொண்டு முடியும் எச்சம் தெரிநிலைப் பெயரெச்சம்."
        ),
        (
            c8_3, t8_3,
            "In 'அழகிய மலர்' (Beautiful flower), what type of participle is 'அழகிய'?",
            "'அழகிய மலர்' என்பதில் 'அழகிய' என்பது எவ்வகை எச்சம்?",
            "Kurippu Peyarechcham", "குறிப்புப் பெயரெச்சம்",
            [("Therilai Peyarechcham", "தெரிநிலைப் பெயரெச்சம்"), ("Therilai Vinaiyechcham", "தெரிநிலை வினையெச்சம்"), ("Kurippu Vinaiyechcham", "குறிப்பு வினையெச்சம்")],
            "'அழகிய' conveys quality without explicit tense and modifies the noun 'மலர்', making it Kurippu Peyarechcham.",
            "காலத்தை வெளிப்படையாகக் காட்டாமல் பண்பை மட்டும் உணர்த்திப் பெயரைக் கொண்டு முடிவது குறிப்புப் பெயரெச்சம்."
        ),
        (
            c8_3, t8_3,
            "In 'படித்து முடித்தான்' (Finished after reading), what grammatical form is 'படித்து'?",
            "'படித்து முடித்தான்' என்பதில் 'படித்து' என்பது எவ்வகை எச்சம்?",
            "Therilai Vinaiyechcham (Explicit adverbial participle)", "தெரிநிலை வினையெச்சம்",
            [("Peyarechcham", "பெயரெச்சம்"), ("Kurippu Vinaiyechcham", "குறிப்பு வினையெச்சம்"), ("Mutrechcham", "முற்றெச்சம்")],
            "'படித்து' explicitly shows past tense and completes its meaning with the verb 'முடித்தான்'.",
            "காலத்தை வெளிப்படையாகக் காட்டி வினைச்சொல்லைக் கொண்டு முடிவது தெரிநிலை வினையெச்சம்."
        ),
        (
            c8_3, t8_3,
            "In 'வள்ளி படித்தனள் மகிழ்ந்தாள்' (Valli read and rejoiced), what is 'படித்தனள்'?",
            "'வள்ளி படித்தனள் மகிழ்ந்தாள்' என்பதில் 'படித்தனள்' என்பது எவ்வகை எச்சம்?",
            "Mutrechcham", "முற்றெச்சம்",
            [("Peyarechcham", "பெயரெச்சம்"), ("Kurippu Vinaimutru", "குறிப்பு வினைமுற்று"), ("Thozhirpeyar", "தொழிற்பெயர்")],
            "When a finite verb (படித்தனள்) functions as a verbal participle (படித்து) modifying another finite verb (மகிழ்ந்தாள்), it is Mutrechcham.",
            "ஒரு வினைமுற்று எச்சப்பொருள் தந்து மற்றொரு வினைமுற்றைக் கொண்டு முடிவது முற்றெச்சம் எனப்படும்."
        ),
        (
            c8_4, t8_4,
            "How many Vezhumai (Grammatical cases) are there in Tamil, and which two have NO case markers (Urubu)?",
            "தமிழில் வேற்றுமைகள் எத்தனை வகைப்படும்? அவற்றுள் உருபு இல்லாத வேற்றுமைகள் எவை?",
            "8 cases; 1st (Ezhuvai) and 8th (Vili)", "8 வகை; முதல் வேற்றுமை மற்றும் எட்டாம் வேற்றுமை",
            [("7 cases; 1st and 7th", "7 வகை; முதல் மற்றும் ஏழாம் வேற்றுமை"), ("8 cases; 2nd and 8th", "8 வகை; இரண்டாம் மற்றும் எட்டாம் வேற்றுமை"), ("6 cases; 1st and 6th", "6 வகை; முதல் மற்றும் ஆறாம் வேற்றுமை")],
            "Tamil has 8 cases; 1st case (எழுவாய்) and 8th case (விளி) have no separate case suffixes (உருபு).",
            "வேற்றுமைகள் 8 வகைப்படும்; அவற்றுள் முதல் (எழுவாய்) மற்றும் எட்டாம் (விளி) வேற்றுமைகளுக்குத் தனி உருபு இல்லை."
        ),
        (
            c8_4, t8_4,
            "Which case marker (Urubu) belongs to the 2nd case (Irandam Vezhumai) and what is its primary role?",
            "இரண்டாம் வேற்றுமை உருபு எது? அதன் முதன்மைப் பொருள் என்ன?",
            "ஐ (Object / Seyappaduporul)", "ஐ (செயப்படுபொருள்)",
            [("ஆல் (Instrument)", "ஆல் (கருவி)"), ("கு (Recipient)", "கு (கொடை)"), ("இன் (Comparison)", "இன் (ஒப்பு)")],
            "The 2nd case marker is 'ஐ' (செயப்படுபொருள் வேற்றுமை), denoting the direct object (e.g., கபிலர் பரணரைப் புகழ்ந்தார்).",
            "இரண்டாம் வேற்றுமை உருபு 'ஐ'; இது ஒரு பெயரைச் செயப்படுபொருளாக மாற்றும் (செயப்படுபொருள் வேற்றுமை)."
        ),
        (
            c8_4, t8_4,
            "What are the case markers of the 3rd case (Moondram Vezhumai)?",
            "மூன்றாம் வேற்றுமை உருபுகள் எவை?",
            "ஆல், ஆன், ஒடு, ஓடு", "ஆல், ஆன், ஒடு, ஓடு",
            [("இன், இல்", "இன், இல்"), ("அது, ஆது, அ", "அது, ஆது, அ"), ("கண், மேல், கீழ்", "கண், மேல், கீழ்")],
            "ஆல், ஆன் denote instrument/agent (கருவி, கருத்தா); ஒடு, ஓடு denote accompaniment (உடனிகழ்ச்சி).",
            "மூன்றாம் வேற்றுமை உருபுகள் ஆல், ஆன் (கருவி, கருத்தா பொருள்) மற்றும் ஒடு, ஓடு (உடனிகழ்ச்சிப் பொருள்)."
        ),
        (
            c8_4, t8_4,
            "In 'முல்லைக்குத் தேர் கொடுத்தான் பாரி', which Vezhumai (case) is used in 'முல்லைக்கு'?",
            "'முல்லைக்குத் தேர் கொடுத்தான் பாரி' என்பதில் 'முல்லைக்கு' எவ்வகை வேற்றுமை?",
            "4th case (Naangaam Vezhumai - கு)", "நான்காம் வேற்றுமை (கு - கொடைப் பொருள்)",
            [("2nd case (ஐ)", "இரண்டாம் வேற்றுமை"), ("5th case (இன்/இல்)", "ஐந்தாம் வேற்றுமை"), ("6th case (அது)", "ஆறாம் வேற்றுமை")],
            "The 4th case marker 'கு' here expresses giving/benefaction (கொடைப்பொருள்).",
            "'கு' என்பது நான்காம் வேற்றுமை உருபு; இங்குக் கொடைப் பொருளில் வந்துள்ளது."
        ),
        (
            c8_4, t8_4,
            "In 'மலையின் வீழ் அருவி' (Waterfall falling from the mountain), which case is expressed by 'இன்'?",
            "'மலையின் வீழ் அருவி' என்பதில் 'இன்' எவ்வகை வேற்றுமைப் பொருளில் வந்துள்ளது?",
            "5th case (Neengal - Separation)", "ஐந்தாம் வேற்றுமை (நீங்கல் பொருள்)",
            [("6th case (Possession)", "ஆறாம் வேற்றுமை (உடைமைப் பொருள்)"), ("7th case (Location)", "ஏழாம் வேற்றுமை (இடப்பொருள்)"), ("3rd case (Instrument)", "மூன்றாம் வேற்றுமை (கருவிப் பொருள்)")],
            "5th case markers இன், இல் express separation (நீங்கல்), comparison (ஒப்பு), boundary (எல்லை), and cause (ஏது).",
            "ஐந்தாம் வேற்றுமை உருபுகள் இல், இன்; இங்கு மலையிலிருந்து நீங்குதல் (நீங்கல் பொருள்) உணர்த்துகிறது."
        ),
        (
            c8_4, t8_4,
            "Which case is known as 'Udamaipporul Vezhumai' (Possessive/Genitive case) and what are its markers?",
            "உரிமைப் பொருளை உணர்த்தும் வேற்றுமை எது? அதன் உருபுகள் யாவை?",
            "6th case (அது, ஆது, அ)", "ஆறாம் வேற்றுமை (அது, ஆது, அ)",
            [("7th case (கண்)", "ஏழாம் வேற்றுமை (கண்)"), ("4th case (கு)", "நான்காம் வேற்றுமை (கு)"), ("5th case (இல், இன்)", "ஐந்தாம் வேற்றுமை (இல், இன்)")],
            "The 6th case (ஆறாம் வேற்றுமை) uses அது, ஆது (singular), அ (plural) and சொல்லுருபு 'உடைய' to indicate possession.",
            "ஆறாம் வேற்றுமை (உருபுகள்: அது, ஆது, அ; சொல்லுருபு: உடைய) உரிமைப் பொருளை உணர்த்தும்."
        ),
        (
            c8_4, t8_4,
            "What is the primary case marker of the 7th case (Ezhaam Vezhumai - Locative)?",
            "ஏழாம் வேற்றுமையின் முதன்மை உருபு எது?",
            "கண் (along with மேல், கீழ், இல், உள், இடம்)", "கண் (மேல், கீழ், இல், உள், இடம்)",
            [("அது", "அது"), ("ஒடு", "ஒடு"), ("கு", "கு")],
            "7th case denotes location or time (இடப்பொருள்), with 'கண்' as its primary marker (e.g., எங்கள் ஊரின்கண் மழை பெய்தது).",
            "ஏழாம் வேற்றுமைக்கு உரிய முதன்மை உருபு 'கண்' ஆகும்; இது இடப்பொருளை உணர்த்தும்."
        ),
        (
            c10_2, t10_2,
            "How many types of Thogainilai Thodargal (Elliptical/Compound phrases) are there in Tamil?",
            "தொகைநிலைத் தொடர்கள் எத்தனை வகைப்படும்?",
            "6 types", "6 வகைப்படும்",
            [("9 types", "9 வகைப்படும்"), ("8 types", "8 வகைப்படும்"), ("5 types", "5 வகைப்படும்")],
            "The 6 types are Vezhumai, Vinai, Panbu, Uvamai, Ummai, and Anmozhi Thogai.",
            "வேற்றுமைத்தொகை, வினைத்தொகை, பண்புத்தொகை, உவமைத்தொகை, உம்மைத்தொகை, அன்மொழித்தொகை எனத் தொகைநிலைத் தொடர் 6 வகைப்படும்."
        ),
        (
            c10_2, t10_2,
            "Which compound phrase is known as 'Kaalam Karandha Peyarechcham' (A participle concealing all three tenses)?",
            "'காலம் கரந்த பெயரெச்சம்' என அழைக்கப்படும் தொகைநிலைத் தொடர் எது?",
            "Vinaithogai (e.g., வீசுதென்றல், கொல்களிறு)", "வினைத்தொகை (எ.கா: வீசுதென்றல், கொல்களிறு)",
            [("Panbuthogai", "பண்புத்தொகை"), ("Ummaithogai", "உம்மைத்தொகை"), ("Uvamaithogai", "உவமைத்தொகை")],
            "Vinaithogai (e.g., வீசுதென்றல் = வீசிய/வீசுகின்ற/வீசும் தென்றல்) conceals past, present, and future tenses.",
            "காலம் காட்டும் இடைநிலையும் பெயரெச்ச விகுதியும் மறைந்து முக்காலத்திற்கும் பொருந்துமாறு வருவது வினைத்தொகை (காலம் கரந்த பெயரெச்சம்)."
        ),
        (
            c10_2, t10_2,
            "Identify the Thogainilai Thodar in 'செங்காந்தள்' (Red Gloriosa lily) and 'வட்டத்தொட்டி'.",
            "'செங்காந்தள்', 'வட்டத்தொட்டி' ஆகியவை எவ்வகைத் தொகைநிலைத் தொடர்கள்?",
            "Panbuthogai (Quality compound)", "பண்புத்தொகை",
            [("Vinaithogai", "வினைத்தொகை"), ("Uvamaithogai", "உவமைத்தொகை"), ("Anmozhithogai", "அன்மொழித்தொகை")],
            "Colour (செம்மை + காந்தள்) and shape (வட்டம் + தொட்டி) with concealed 'ஆகிய'/'ஆன' form Panbuthogai.",
            "நிறம், வடிவம், சுவை, அளவு ஆகிய பண்புகளைக் குறிக்கும் பண்புப்பெயருக்கும் பெயர்ச்சொல்லுக்கும் இடையில் 'ஆகிய', 'ஆன' மறைந்து வருவது பண்புத்தொகை."
        ),
        (
            c10_2, t10_2,
            "What type of compound is 'மார்கழித் திங்கள்' or 'சாரைப்பாம்பு'?",
            "'மார்கழித் திங்கள்', 'சாரைப்பாம்பு' ஆகியவை எவ்வகைப் பண்புத்தொகை?",
            "Irupeyarottu Panbuthogai", "இருபெயரொட்டுப் பண்புத்தொகை",
            [("Ummaithogai", "உம்மைத்தொகை"), ("Vezhumaithogai", "வேற்றுமைத்தொகை"), ("Uvamaithogai", "உவமைத்தொகை")],
            "A specific noun (சாரை) followed by a general noun (பாம்பு) with 'ஆகிய' hidden in between is Irupeyarottu Panbuthogai.",
            "சிறப்புப்பெயர் முன்னும் பொதுப்பெயர் பின்னும் நின்று இடையில் 'ஆகிய' என்ற பண்புருபு மறைந்து வருவது இருபெயரொட்டுப் பண்புத்தொகை."
        ),
        (
            c10_2, t10_2,
            "Identify the Thogainilai Thodar in 'மலர்க்கை' (Flower-like hand).",
            "'மலர்க்கை' என்பது எவ்வகைத் தொகைநிலைத் தொடர்?",
            "Uvamaithogai (Simile compound)", "உவமைத்தொகை",
            [("Uruvagam", "உருவகம்"), ("Panbuthogai", "பண்புத்தொகை"), ("Vinaithogai", "வினைத்தொகை")],
            "'மலர் போன்ற கை' has the simile particle 'போன்ற' concealed between Uvamam (மலர்) and Uvameyam (கை).",
            "உவமைக்கும் உவமேயத்திற்கும் இடையில் 'போன்ற' என்னும் உவம உருபு மறைந்து வருவது உவமைத்தொகை (மலர் போன்ற கை)."
        ),
        (
            c10_2, t10_2,
            "Identify the Thogainilai Thodar in 'அண்ணன் தம்பி' and 'தாய்சேய்'.",
            "'அண்ணன் தம்பி', 'தாய்சேய்' என்பவை எவ்வகைத் தொகைநிலைத் தொடர்கள்?",
            "Ummaithogai", "உம்மைத்தொகை",
            [("Ennummai", "எண்ணும்மை"), ("Anmozhithogai", "அன்மொழித்தொகை"), ("Vezhumaithogai", "வேற்றுமைத்தொகை")],
            "When the conjunction 'உம்' is hidden both medially and finally (அண்ணனும் தம்பியும்), it is Ummaithogai.",
            "இரு சொற்களுக்கு இடையிலும் இறுதியிலும் 'உம்' என்ற இடைச்சொல் மறைந்து வருவது உம்மைத்தொகை."
        ),
        (
            c10_2, t10_2,
            "In 'சிவப்புச் சட்டை பேசினார்' (The red shirt spoke — referring to the person wearing it), what compound is 'சிவப்புச் சட்டை'?",
            "'சிவப்புச் சட்டை பேசினார்' என்பதில் 'சிவப்புச் சட்டை' என்பது எவ்வகைத் தொகை?",
            "Anmozhithogai (Exocentric compound)", "அன்மொழித்தொகை",
            [("Panbuthogai only", "பண்புத்தொகை மட்டும்"), ("Uvamaithogai", "உவமைத்தொகை"), ("Vezhumaithogai", "வேற்றுமைத்தொகை")],
            "It refers to a person external to the literal words 'red' and 'shirt' (அல்லாத மொழி), hence Panbuthogai-purathu-pirandha Anmozhithogai.",
            "வேற்றுமை, வினை, பண்பு, உவமை, உம்மை ஆகிய ஐந்து தொகைகளுக்குப் புறத்தே அல்லாத பிற சொற்கள் மறைந்து நின்று பொருள் தருவது அன்மொழித்தொகை."
        ),
        (
            c10_2, t10_2,
            "What type of compound is 'தேர்ப்பாகன்' (தேரை ஓட்டும் பாகன்)?",
            "'தேர்ப்பாகன்' (தேரை ஓட்டும் பாகன்) என்பது எவ்வகைத் தொகை?",
            "Irandam Vezhumai Urubum Payanum Udanthokka Thogai", "இரண்டாம் வேற்றுமை உருபும் பயனும் உடன்தொக்க தொகை",
            [("Irandam Vezhumaithogai", "இரண்டாம் வேற்றுமைத்தொகை"), ("Vinaithogai", "வினைத்தொகை"), ("Panbuthogai", "பண்புத்தொகை")],
            "Both the 2nd case marker 'ஐ' and the explanatory verb 'ஓட்டும்' are concealed in 'தேர்ப்பாகன்'.",
            "வேற்றுமை உருபும் (ஐ) அதன் பொருளை விளக்கும் பயனும் (ஓட்டும்) சேர்ந்து மறைந்து வருவதால் இது இரண்டாம் வேற்றுமை உருபும் பயனும் உடன்தொக்க தொகை."
        ),
        (
            c10_3, t10_3,
            "How many types of Thogaanilai Thodargal (Non-elliptical phrases) are there in Tamil?",
            "தொகாநிலைத் தொடர்கள் எத்தனை வகைப்படும்?",
            "9 types", "9 வகைப்படும்",
            [("6 types", "6 வகைப்படும்"), ("8 types", "8 வகைப்படும்"), ("7 types", "7 வகைப்படும்")],
            "The 9 types are: Ezhuvai, Vili, Vinaimutru, Peyarechcha, Vinaiyechcha, Vezhumai, Idaisol, Urisol, and Adukku Thodar.",
            "எழுவாய்த் தொடர், விளித்தொடர், வினைமுற்றுத் தொடர், பெயரெச்சத் தொடர், வினையெச்சத் தொடர், வேற்றுமைத் தொடர், இடைச்சொல் தொடர், உரிச்சொல் தொடர், அடுக்குத்தொடர் என 9 வகைப்படும்."
        ),
        (
            c10_3, t10_3,
            "Identify the Thogaanilai Thodar in 'நண்பா எழுது!' (Friend, write!).",
            "'நண்பா எழுது!' என்பது எவ்வகைத் தொகாநிலைத் தொடர்?",
            "Vili Thodar (Vocative phrase)", "விளித்தொடர்",
            [("Ezhuvai Thodar", "எழுவாய்த் தொடர்"), ("Vinaimutru Thodar", "வினைமுற்றுத் தொடர்"), ("Idaisol Thodar", "இடைச்சொல் தொடர்")],
            "'நண்பா' is in the vocative (8th case) followed by the predicate 'எழுது', making it a Vili Thodar.",
            "விளியுடன் (நண்பா) வினை (எழுது) தொடர்வது விளித்தொடர் எனப்படும்."
        ),
        (
            c10_3, t10_3,
            "Identify the Thogaanilai Thodar in 'மற்றொன்று' (மற்று + ஒன்று).",
            "'மற்றொன்று' என்பது எவ்வகைத் தொகாநிலைத் தொடர்?",
            "Idaisol Thodar", "இடைச்சொல் தொடர்",
            [("Urisol Thodar", "உரிச்சொல் தொடர்"), ("Adukku Thodar", "அடுக்குத்தொடர்"), ("Vezhumai Thodar", "வேற்றுமைத் தொடர்")],
            "'மற்று' is an Idaisol (particle) followed by 'ஒன்று', forming an Idaisol Thodar.",
            "'மற்று' என்ற இடைச்சொல்லுடன் 'ஒன்று' என்ற சொல் தொடர்ந்து வருவது இடைச்சொல் தொடர்."
        ),
        (
            c8_5, t8_5,
            "What is the key difference between Adukku Thodar (e.g., வருக வருக) and Irattaikkilavi (e.g., சலசல)?",
            "அடுக்குத்தொடருக்கும் இரட்டைக்கிளவிக்கும் இடையே உள்ள முக்கிய வேறுபாடு என்ன?",
            "Adukku Thodar gives meaning when split; Irattaikkilavi does NOT give meaning when split", "அடுக்குத்தொடர் பிரித்தால் பொருள் தரும்; இரட்டைக்கிளவி பிரித்தால் பொருள் தராது",
            [("Irattaikkilavi can repeat up to 4 times", "இரட்டைக்கிளவி நான்கு முறை அடுக்கி வரும்"), ("Adukku Thodar always occurs as 2 words only", "அடுக்குத்தொடர் இரண்டு முறை மட்டுமே வரும்"), ("Irattaikkilavi expresses fear only", "இரட்டைக்கிளவி அச்சப் பொருளில் மட்டுமே வரும்")],
            "Adukku Thodar repeats 2 to 4 times and each part has meaning; Irattaikkilavi repeats strictly twice and is meaningless when split.",
            "அடுக்குத்தொடர் பிரித்தால் பொருள் தரும், 2 முதல் 4 முறை அடுக்கி வரும்; இரட்டைக்கிளவி பிரித்தால் பொருள் தராது, இரட்டையாக மட்டுமே வரும்."
        ),
        (
            c8_6, t8_6,
            "When two words combine without any sound change (e.g., வாழை + மரம் = வாழைமரம்), what type of Punarchi is it?",
            "நிலைமொழியும் வருமொழியும் எவ்வித மாற்றமும் இன்றி இணைவது (எ.கா: வாழை + மரம் = வாழைமரம்) எவ்வகைப் புணர்ச்சி?",
            "Iyalbu Punarchi (Natural combination)", "இயல்புப் புணர்ச்சி",
            [("Thondral Vikaaram", "தோன்றல் விகாரம்"), ("Thirithal Vikaaram", "திரிதல் விகாரம்"), ("Keduthal Vikaaram", "கெடுதல் விகாரம்")],
            "When no letter is added, changed, or dropped during joining, it is Iyalbu Punarchi.",
            "இரு சொற்கள் இணையும்போது எந்த எழுத்தும் தோன்றாமலும் திரியாமலும் கெடாமலும் இயல்பாகப் புணர்வது இயல்புப் புணர்ச்சி."
        ),
        (
            c8_6, t8_6,
            "What are the three types of Vikaara Punarchi (Modified sandhi)?",
            "விகாரப் புணர்ச்சி எத்தனை வகைப்படும்? அவை யாவை?",
            "3 types: Thondral (addition), Thirithal (change), Keduthal (deletion)", "3 வகை: தோன்றல், திரிதல், கெடுதல்",
            [("2 types: Iyalbu and Vikaaram", "2 வகை: இயல்பு, விகாரம்"), ("4 types: Uyir, Mei, Udambadu, Ottru", "4 வகை: உயிர், மெய், உடம்படு, ஒற்று"), ("3 types: Mun, Pin, Idai", "3 வகை: முன், பின், இடை")],
            "Vikaara Punarchi comprises Thondral (வாழை+பழம்=வாழைப்பழம்), Thirithal (பால்+குடம்=பாற்குடம்), and Keduthal (மரம்+வேர்=மரவேர்).",
            "தோன்றல், திரிதல், கெடுதல் ஆகிய மூன்றும் விகாரப் புணர்ச்சியின் வகைகளாகும்."
        ),
        (
            c8_6, t8_6,
            "In 'மரம் + வேர் = மரவேர்', which type of Vikaara Punarchi has taken place?",
            "'மரம் + வேர் = மரவேர்' என்பதில் நிகழ்ந்துள்ள விகாரப் புணர்ச்சி எது?",
            "Keduthal Vikaaram (Deletion of ம்)", "கெடுதல் விகாரம் ('ம்' கெட்டது)",
            [("Thondral Vikaaram", "தோன்றல் விகாரம்"), ("Thirithal Vikaaram", "திரிதல் விகாரம்"), ("Iyalbu Punarchi", "இயல்புப் புணர்ச்சி")],
            "The final consonant 'ம்' of 'மரம்' is dropped (கெடுதல்) before 'வேர்'.",
            "'மரம்' என்பதில் உள்ள 'ம்' கெட்டு 'மரவேர்' எனப் புணர்ந்துள்ளதால் இது கெடுதல் விகாரம்."
        ),
        (
            c8_6, t8_6,
            "In 'பொன் + குடம் = பொற்குடம்', which type of Vikaara Punarchi has taken place?",
            "'பொன் + குடம் = பொற்குடம்' என்பதில் நிகழ்ந்துள்ள விகாரம் எது?",
            "Thirithal Vikaaram (ன் changes to ற்)", "திரிதல் விகாரம் ('ன்' என்பது 'ற்' ஆகத் திரிந்தது)",
            [("Thondral Vikaaram", "தோன்றல் விகாரம்"), ("Keduthal Vikaaram", "கெடுதல் விகாரம்"), ("Iyalbu Punarchi", "இயல்புப் புணர்ச்சி")],
            "Here 'ன்' transforms (திரிதல்) into 'ற்' before 'குடம்'.",
            "'பொன்' என்பதில் உள்ள 'ன்' மெய் 'ற்' ஆகத் திரிந்ததால் இது திரிதல் விகாரம்."
        ),
        (
            c9_6, t9_6,
            "Which two consonants serve as Udambadumei (glides inserted between two vowels during Punarchi)?",
            "உயிரீற்றின் முன் உயிர் வரும்போது இடையில் தோன்றும் உடம்படுமெய்கள் எவை?",
            "ய் and வ்", "ய் மற்றும் வ்",
            [("க் and ச்", "க் மற்றும் ச்"), ("ட் and ற்", "ட் மற்றும் ற்"), ("ம் and ன்", "ம் மற்றும் ன்")],
            "'ய்' appears after இ, ஈ, ஐ (மணி + அடி = மணியடி); 'வ்' appears after other vowels (பூ + இதழ் = பூவிதழ்); after ஏ, both ய் and வ் can occur.",
            "இ, ஈ, ஐ வழி யவ்வும், ஏனை உயிர்வழி வவ்வும், ஏ முன் இவ்விருமையும் உடம்படுமெய்யாகத் தோன்றும்."
        ),
        (
            c9_6, t9_6,
            "Which Punarchi rule applies to 'மாசற்றார்' (மாசு + அற்றார்)?",
            "'மாசு + அற்றார் = மாசற்றார்' என்பதில் பயின்றுவரும் புணர்ச்சி விதி எது?",
            "Uyirvarin Ukkural Meivittodum + Udalmel Uyirvandhu Onruvathu Iyalbe", "உயிர்வரின் உக்குறள் மெய்விட்டோடும் + உடல்மேல் உயிர்வந்து ஒன்றுவது இயல்பே",
            [("Eepothal + Inamigal", "ஈறுபோதல் + இனமிகல்"), ("Thanikkuril Mun Ottru", "தனிக்குறில் முன் ஒற்று உயிர்வரின் இரட்டும்"), ("Mavveeru Ottrazhindhu", "மவ்வீறு ஒற்றழிந்து உயிரீறு ஒப்பவும்")],
            "In மாசு + அற்றார், the Kutriyalugaram 'உ' drops before vowel 'அ' (மாச் + அற்றார்), then ச் + அ = ச -> மாசற்றார்.",
            "மாசு + அற்றார் -> 'உயிர்வரின் உக்குறள் மெய்விட்டோடும்' என்ற விதிப்படி மாச் + அற்றார் -> 'உடல்மேல் உயிர்வந்து ஒன்றுவது இயல்பே' -> மாசற்றார்."
        ),
        (
            c9_6, t9_6,
            "Which Punarchi rule explains 'கல் + எறிந்தான் = கல்லெறிந்தான்' and 'கண் + அழகு = கண்ணழகு'?",
            "'கல் + எறிந்தான் = கல்லெறிந்தான்' என்பதில் பயன்படும் புணர்ச்சி விதி எது?",
            "Thanikkuril Mun Ottru Uyirvarin Irattum", "தனிக்குறில் முன் ஒற்று உயிர்வரின் இரட்டும்",
            [("Uyirvarin Ukkural Meivittodum", "உயிர்வரின் உக்குறள் மெய்விட்டோடும்"), ("Eepothal", "ஈறுபோதல்"), ("Aadhi Needal", "ஆதிநீடல்")],
            "A consonant following a single short vowel doubles when followed by a vowel (கல் -> கல்ல் + எறிந்தான் = கல்லெறிந்தான்).",
            "தனிக்குறில் முன் உள்ள ஒற்று (ல்) உயிர் (எ) வரும்போது இரட்டித்து (கல்ல் + எறிந்தான் = கல்லெறிந்தான்) புணரும்."
        ),
        (
            c9_6, t9_6,
            "In 'செந்தமிழ்' (செம்மை + தமிழ்), which Panpuppeyar Punarchi rules operate?",
            "'செம்மை + தமிழ் = செந்தமிழ்' என்பதில் செயல்படும் பண்புப்பெயர் புணர்ச்சி விதிகள் எவை?",
            "Eepothal (மை drops) and Munnindra Mei Thirithal (ம் -> ந்)", "ஈறுபோதல் ('மை' கெடுதல்) மற்றும் முன்னின்ற மெய் திரிதல் ('ம்' -> 'ந்')",
            [("Eepothal and Aadhi Needal", "ஈறுபோதல் மற்றும் ஆதிநீடல்"), ("Eepothal and Inamigal", "ஈறுபோதல் மற்றும் இனமிகல்"), ("Eepothal and Idaiyugaram Iyyadhal", "ஈறுபோதல் மற்றும் இடையுகரம் இய்யாதல்")],
            "செம்மை + தமிழ் -> ஈறுபோதல் -> செம் + தமிழ் -> முன்னின்ற மெய் திரிதல் (ம் becomes ந் before த்) -> செந்தமிழ்.",
            "செம்மை + தமிழ் -> 'ஈறுபோதல்' (செம் + தமிழ்) -> 'முன்னின்ற மெய் திரிதல்' (ம் -> ந்) -> செந்தமிழ்."
        ),
        (
            c9_3, t9_3,
            "In which of the following contexts does Vallinam (க், ச், த், ப்) ALWAYS double (Vallinam Migum)?",
            "பின்வரும் எந்த இடத்தில் வல்லினம் கட்டாயம் மிகும்?",
            "After 2nd and 4th case markers (ஐ, கு) — e.g., தலையைக் காட்டு, எனக்குத் தெரியும்", "இரண்டாம், நான்காம் வேற்றுமை விரிகளில் (ஐ, கு) — எ.கா: தலையைக் காட்டு, எனக்குத் தெரியும்",
            [("In Vinaithogai (e.g., ஊறுகாய்)", "வினைத்தொகையில் (எ.கா: ஊறுகாய்)"), ("In Ummaithogai (e.g., தாய்தந்தை)", "உம்மைத்தொகையில் (எ.கா: தாய்தந்தை)"), ("After Viyangol Vinaimutru (e.g., வாழ்க தமிழ்)", "வியங்கோள் வினைமுற்றுப் பின் (எ.கா: வாழ்க தமிழ்)")],
            "Vallinam always doubles after explicit 2nd case (ஐ) and 4th case (கு) markers, and after அ, இ, எ demonstrative/interrogative words (அந்த, இந்த, எந்த).",
            "இரண்டாம் வேற்றுமை உருபு (ஐ), நான்காம் வேற்றுமை உருபு (கு) ஆகியவற்றின் பின் வல்லினம் கட்டாயம் மிகும்."
        ),
        (
            c9_3, t9_3,
            "Why does Vallinam double in 'படித்துப் பார்த்தான்' and 'ஓடிச் சென்றான்'?",
            "'படித்துப் பார்த்தான்', 'ஓடிச் சென்றான்' ஆகிய தொடர்களில் வல்லினம் மிகக் காரணம் என்ன?",
            "After இகர, உகர (அகர/இகர/வன்தொடர்) Vinaiyechcham, Vallinam doubles", "இகர, வன்தொடர் குற்றியலுகர வினையெச்சங்களின் பின் வல்லினம் மிகும்",
            [("After Peyarechcham", "பெயரெச்சத்தின் பின்"), ("In Ezhuvai Thodar", "எழுவாய்த் தொடரில்"), ("In Adukku Thodar", "அடுக்குத்தொடரில்")],
            "After adverbial participles ending in 'அ' (பார்க்கச் சென்றான்), 'இ' (ஓடிச் சென்றான்), and Van-thodar 'உ' (படித்துப் பார்த்தான்), Vallinam doubles.",
            "அகர, இகர ஈற்று வினையெச்சங்கள் மற்றும் வன்தொடர் குற்றியலுகர வினையெச்சங்களின் பின் வல்லினம் மிகும்."
        ),
        (
            c9_3, t9_3,
            "Choose the grammatically correct sentence with proper Vallinam doubling:",
            "வல்லினம் மிகும் இடத்தைச் சரியாகப் பயன்படுத்திய தொடர் எது?",
            "அந்தப் புத்தகம் எனக்குக் கிடைத்தது", "அந்தப் புத்தகம் எனக்குக் கிடைத்தது",
            [("அந்த புத்தகம் எனக்கு கிடைத்தது", "அந்த புத்தகம் எனக்கு கிடைத்தது"), ("அந்தப் புத்தகம் எனக்கு கிடைத்தது", "அந்தப் புத்தகம் எனக்கு கிடைத்தது"), ("அந்த புத்தகம் எனக்குக் கிடைத்தது", "அந்த புத்தகம் எனக்குக் கிடைத்தது")],
            "Vallinam doubles after 'அந்த' (அந்தப் புத்தகம்) and after 4th case 'கு' (எனக்குக் கிடைத்தது).",
            "'அந்த' என்னும் சுட்டுப்பெயரின் பின்னும், நான்காம் வேற்றுமை உருபு 'கு' பின்னும் வல்லினம் மிகும்."
        ),
        (
            c9_4, t9_4,
            "In which of the following grammatical constructions does Vallinam NEVER double (Vallinam Migaa)?",
            "பின்வரும் எந்த இடத்தில் வல்லினம் மிகாது?",
            "In Ezhuvai Thodar, Vinaithogai, and Ummaithogai", "எழுவாய்த் தொடர், வினைத்தொகை, உம்மைத்தொகை ஆகியவற்றில்",
            [("After 'அந்த', 'இந்த', 'எந்த'", "'அந்த', 'இந்த', 'எந்த' ஆகியவற்றின் பின்"), ("In Irupeyarottu Panbuthogai", "இருபெயரொட்டுப் பண்புத்தொகையில்"), ("After 'ஆக', 'போல' particles", "'ஆக', 'போல' ஆகியவற்றின் பின்")],
            "Vallinam does NOT double in Ezhuvai Thodar (குதிரை தாண்டியது), Vinaithogai (சுடுசோறு), Ummaithogai (தாய்தந்தை), or after Peyarechcham (வந்த பையன்).",
            "எழுவாய்த் தொடர், வினைத்தொகை, உம்மைத்தொகை, பெயரெச்சம், வியங்கோள் வினைமுற்று ஆகியவற்றின் பின் வல்லினம் மிகாது."
        ),
        (
            c9_4, t9_4,
            "Choose the grammatically correct form (Vallinam Migaa rule) for 'அது + சென்றது' and 'எது + கண்டாய்':",
            "வல்லினம் மிகா இடத்திற்குச் சரியான எடுத்துக்காட்டு எது?",
            "அது சென்றது, எது கண்டாய்", "அது சென்றது, எது கண்டாய்",
            [("அதுச் சென்றது, எதுக் கண்டாய்", "அதுச் சென்றது, எதுக் கண்டாய்"), ("அதுச் சென்றது, எது கண்டாய்", "அதுச் சென்றது, எது கண்டாய்"), ("அது சென்றது, எதுக் கண்டாய்", "அது சென்றது, எதுக் கண்டாய்")],
            "After 'அது', 'இது', 'எது' (demonstrative/interrogative pronouns), Vallinam does NOT double.",
            "'அது', 'இது', 'எது' ஆகிய சுட்டு, வினாப் பெயர்களின் பின் வல்லினம் மிகாது."
        ),
        (
            c9_4, t9_4,
            "Why does Vallinam NOT double in 'பார்த்த பையன்' and 'பாடிய கவிதை'?",
            "'பார்த்த பையன்', 'பாடிய கவிதை' ஆகியவற்றில் வல்லினம் மிகாமைக்குக் காரணம் என்ன?",
            "Vallinam does not double after a Peyarechcham (except ஈறுகெட்ட எதிர்மறைப் பெயரெச்சம்)", "பெயரெச்சத்தின் பின் வல்லினம் மிகாது (ஈறுகெட்ட எதிர்மறைப் பெயரெச்சம் தவிர)",
            [("They are Vinaithogai", "அவை வினைத்தொகைகள்"), ("They are Vili Thodar", "அவை விளித்தொடர்கள்"), ("They are Adukku Thodar", "அவை அடுக்குத்தொடர்கள்")],
            "Standard Peyarechcham (பார்த்த, பாடிய) does not take Vallinam doubling, whereas Eeruketta Ethirmarai Peyarechcham (ஓடாத் தேர்) does.",
            "பெயரெச்சத்தின் பின் வல்லினம் மிகாது; ஆனால் ஈறுகெட்ட எதிர்மறைப் பெயரெச்சத்தின் பின் (எ.கா: கூவாக்குயில்) வல்லினம் மிகும்."
        ),
        (
            c7_4, t7_4,
            "In 'வீட்டிற்கு வெள்ளை அடித்தான்' (He whitewashed the house), what type of Aagupeyar (Metonymy) is 'வெள்ளை'?",
            "'வீட்டிற்கு வெள்ளை அடித்தான்' என்பதில் 'வெள்ளை' என்பது எவ்வகை ஆகுபெயர்?",
            "Panbaagupeyar (Quality metonymy)", "பண்பாகுபெயர்",
            [("Porulaagupeyar", "பொருளாகுபெயர்"), ("Idavaagupeyar", "இடவாகுபெயர்"), ("Sinaiaagupeyar", "சினையாகுபெயர்")],
            "The colour 'வெள்ளை' (white) stands for the whitewash/lime paint, making it Panbaagupeyar (குணவாகுபெயர்).",
            "வெள்ளை என்ற பண்பின் பெயர் சுண்ணாம்புப் பூச்சிற்கு ஆகி வந்ததால் இது பண்பாகுபெயர் (குணவாகுபெயர்)."
        ),
        (
            c7_4, t7_4,
            "In 'உலகம் மகிழ்ந்தது' (The world rejoiced) and 'இந்தியா வென்றது' (India won), what type of Aagupeyar is used?",
            "'உலகம் மகிழ்ந்தது', 'இந்தியா வென்றது' ஆகியவற்றில் பயின்றுவரும் ஆகுபெயர் எது?",
            "Idavaagupeyar (Place metonymy)", "இடவாகுபெயர்",
            [("Kaalavaagupeyar", "காலவாகுபெயர்"), ("Thozhilaagupeyar", "தொழிலாகுபெயர்"), ("Porulaagupeyar", "பொருளாகுபெயர்")],
            "The place name (உலகம் / இந்தியா) stands for the people/team belonging to that place: Idavaagupeyar.",
            "இடத்தின் பெயர் அவ்விடத்திலுள்ள மக்களுக்கு/வீரர்களுக்கு ஆகி வருவது இடவாகுபெயர்."
        ),
        (
            c7_4, t7_4,
            "In 'முல்லை சூடினாள்' (She wore jasmine — referring to the flower) and 'வெற்றிலை நட்டான்' (He planted betel leaf — referring to the vine), what are the two Aagupeyars respectively?",
            "'முல்லை சூடினாள்', 'வெற்றிலை நட்டான்' ஆகியவற்றில் உள்ள ஆகுபெயர்கள் முறையே எவை?",
            "Porulaagupeyar and Sinaiaagupeyar", "பொருளாகுபெயர் மற்றும் சினையாகுபெயர்",
            [("Sinaiaagupeyar and Porulaagupeyar", "சினையாகுபெயர் மற்றும் பொருளாகுபெயர்"), ("Idavaagupeyar and Kaalavaagupeyar", "இடவாகுபெயர் மற்றும் காலவாகுபெயர்"), ("Panbaagupeyar and Thozhilaagupeyar", "பண்பாகுபெயர் மற்றும் தொழிலாகுபெயர்")],
            "முல்லை (whole plant -> flower) is Porulaagupeyar; வெற்றிலை (leaf/part -> whole vine) is Sinaiaagupeyar.",
            "முதற்பொருளின் பெயர் (முல்லை) அதன் சினைக்கு (பூ) ஆகி வருவது பொருளாகுபெயர்; சினையின் பெயர் (வெற்றிலை) முதற்பொருளுக்கு (கொடி) ஆகி வருவது சினையாகுபெயர்."
        ),
        (
            c7_4, t7_4,
            "In 'கார் அறுத்தான்' (Harvested the monsoon crop) and 'பொங்கல் உண்டான்' (Ate Pongal), what are the Aagupeyars respectively?",
            "'கார் அறுத்தான்', 'பொங்கல் உண்டான்' ஆகியவற்றில் உள்ள ஆகுபெயர்கள் முறையே எவை?",
            "Kaalavaagupeyar and Thozhilaagupeyar", "காலவாகுபெயர் மற்றும் தொழிலாகுபெயர்",
            [("Thozhilaagupeyar and Kaalavaagupeyar", "தொழிலாகுபெயர் மற்றும் காலவாகுபெயர்"), ("Karuviaagupeyar and Kaariyavaagupeyar", "கருவியாகுபெயர் மற்றும் காரியவாகுபெயர்"), ("Ennal and Eduththal", "எண்ணல் மற்றும் எடுத்தல் அளவை ஆகுபெயர்")],
            "கார் (rainy season -> crop grown in that season) is Kaalavaagupeyar; பொங்கல் (act of boiling -> the dish) is Thozhilaagupeyar.",
            "'கார்' என்ற காலப்பெயர் பயிருக்கு ஆகி வந்தது காலவாகுபெயர்; 'பொங்கல்' என்ற தொழிற்பெயர் உணவுக்கு ஆகி வந்தது தொழிலாகுபெயர்."
        ),
        (
            c7_4, t7_4,
            "In 'இரண்டு கிலோ கொடு' (Give two kilograms) and 'நான்கு லிட்டர் வாங்கு' (Buy four litres), which Alavai Aagupeyars are used?",
            "'இரண்டு கிலோ கொடு', 'நான்கு லிட்டர் வாங்கு' ஆகியவை முறையே எவ்வகை அளவை ஆகுபெயர்கள்?",
            "Eduththal (Weight) and Mugaththal (Volume)", "எடுத்தலளவை மற்றும் முகத்தலளவை ஆகுபெயர்கள்",
            [("Ennal and Neettal", "எண்ணலளவை மற்றும் நீட்டலளவை"), ("Neettal and Eduththal", "நீட்டலளவை மற்றும் எடுத்தலளவை"), ("Mugaththal and Ennal", "முகத்தலளவை மற்றும் எண்ணலளவை")],
            "Weight (கிலோ) is Eduththal Alavai; liquid volume (லிட்டர்) is Mugaththal Alavai; length (மீட்டர்) is Neettal Alavai.",
            "எடுத்து நிறுக்கும் எடை (கிலோ) எடுத்தலளவை; முகந்து அளக்கும் திரவம் (லிட்டர்) முகத்தலளவை ஆகுபெயர் ஆகும்."
        ),
        (
            c10_5, t10_5,
            "How many types of Vinaa (Questions) and Vidai (Answers) are classified in Tamil grammar (Nannool)?",
            "தமிழ் இலக்கணத்தில் வினா மற்றும் விடை ஆகியவை முறையே எத்தனை வகைப்படும்?",
            "6 types of Vinaa and 8 types of Vidai", "வினா 6 வகை, விடை 8 வகை",
            [("8 types of Vinaa and 6 types of Vidai", "வினா 8 வகை, விடை 6 வகை"), ("5 types of Vinaa and 7 types of Vidai", "வினா 5 வகை, விடை 7 வகை"), ("6 types of Vinaa and 6 types of Vidai", "வினா 6 வகை, விடை 6 வகை")],
            "Vinaa has 6 types (அறி, அறியா, ஐய, கொளல், கொடை, ஏவல்); Vidai has 8 types (3 வெளிப்படை + 5 குறிப்பு).",
            "வினா 6 வகைப்படும் (அறிவினா, அறியாவினா, ஐயவினா, கொளல்வினா, கொடைவினா, ஏவல்வினா); விடை 8 வகைப்படும்."
        ),
        (
            c10_5, t10_5,
            "A teacher asks a student, 'What is the meaning of this poem?' despite knowing the answer. What type of Vinaa is this?",
            "ஆசிரியர் மாணவரிடம் 'இப்பாடலின் பொருள் யாது?' எனத் தனக்குத் தெரிந்த ஒன்றைக் கேட்பது எவ்வகை வினா?",
            "Arivinaa (Testing question)", "அறிவினா",
            [("Ariyaavinaa", "அறியாவினா"), ("Aiyavinaa", "ஐயவினா"), ("Kolalvinaa", "கொளல்வினா")],
            "Asking a question whose answer the speaker already knows, to test the listener's knowledge, is Arivinaa.",
            "தான் விடை அறிந்திருந்தும் பிறர் அறிந்துள்ளாரா என அறியக் கேட்கும் வினா அறிவினா எனப்படும்."
        ),
        (
            c10_5, t10_5,
            "'கடைக்காரரே, பருப்பு உள்ளதா?' (Shopkeeper, do you have lentils?) is an example of which Vinaa?",
            "'கடைக்காரரே, பருப்பு உள்ளதா?' என்பது எவ்வகை வினா?",
            "Kolalvinaa (Question to buy/acquire)", "கொளல்வினா",
            [("Kodaivinaa", "கொடைவினா"), ("Evalvinaa", "ஏவல்வினா"), ("Aiyavinaa", "ஐயவினா")],
            "Asking with the intention of buying or acquiring an item is Kolalvinaa; asking to give away is Kodaivinaa.",
            "தான் ஒரு பொருளை வாங்கிக் கொள்ளும் பொருட்டுக் கேட்கும் வினா கொளல்வினா ஆகும்."
        ),
        (
            c10_5, t10_5,
            "To the question 'Will you play?', replying 'My leg hurts' (கால் வலிக்கும்) is what type of Vidai?",
            "'விளையாட வருகிறாயா?' என்ற வினாவிற்கு 'கால் வலிக்கும்' என்று கூறுவது எவ்வகை விடை?",
            "Uruvathu Kooral Vidai (Stating what will happen)", "உறுவது கூறல் விடை",
            [("Utrathu Uraiththal Vidai", "உற்றது உரைத்தல் விடை"), ("Inamozhi Vidai", "இனமொழி விடை"), ("Marai Vidai", "மறை விடை")],
            "Stating a future consequence ('கால் வலிக்கும்') is Uruvathu Kooral; stating a current condition ('கால் வலிக்கிறது') is Utrathu Uraiththal.",
            "வினாவிற்கு விடையாக இனிமேல் நேர்வதைக் கூறுவது உறுவது கூறல் விடை (கால் வலிக்கும்); ஏற்கெனவே நேர்ந்ததைக் கூறுவது உற்றது உரைத்தல் (கால் வலிக்கிறது)."
        ),
        (
            c10_5, t10_5,
            "To the question 'Can you sing?', replying 'I can dance' (ஆடத் தெரியும்) is what type of Vidai?",
            "'உனக்குப் பாடத் தெரியுமா?' என்ற வினாவிற்கு 'ஆடத் தெரியும்' என்பது எவ்வகை விடை?",
            "Inamozhi Vidai (Related/Allied answer)", "இனமொழி விடை",
            [("Ner Vidai", "நேர் விடை"), ("Eval Vidai", "ஏவல் விடை"), ("Vinaa Ethir Vinaadhal", "வினா எதிர் வினாதல் விடை")],
            "Answering with a related/allied skill or thing (singing -> dancing) is Inamozhi Vidai.",
            "வினாவிற்கு விடையாக அதற்கு இனமான மற்றொன்றை விடையாகக் கூறுவது இனமொழி விடை."
        ),
        (
            c10_5, t10_5,
            "How many types of Porulkol (Ways of construing meaning in a poem) are there in Tamil grammar?",
            "செய்யுளில் சொற்களைப் பொருளுக்கு ஏற்றவாறு சேர்த்துப் பொருள் கொள்ளும் பொருள்கோள் எத்தனை வகைப்படும்?",
            "8 types", "8 வகைப்படும்",
            [("6 types", "6 வகைப்படும்"), ("4 types", "4 வகைப்படும்"), ("10 types", "10 வகைப்படும்")],
            "The 8 types of Porulkol are Aatruneer, Mozhimaatru, Niralnirai, Virpoottu, Thaappisai, Alaimaripaappu, Kondukoottu, and Adimarimaatru.",
            "ஆற்றுநீர், மொழிமாற்று, நிரல்நிறை, விற்பூட்டு, தாப்பிசை, அளைமறிபாப்பு, கொண்டுகூட்டு, அடிமறிமாற்று எனப் பொருள்கோள் 8 வகைப்படும்."
        ),
        (
            c10_5, t10_5,
            "Which Porulkol is illustrated in the Thirukkural 'அன்பும் அறனும் உடைத்தாயின் இல்வாழ்க்கை / பண்பும் பயனும் அது'?",
            "'அன்பும் அறனும் உடைத்தாயின் இல்வாழ்க்கை / பண்பும் பயனும் அது' என்ற குறளில் பயின்றுவரும் பொருள்கோள் எது?",
            "Murai Niralnirai Porulkol", "முறை நிரல்நிறைப் பொருள்கோள்",
            [("Aatruneer Porulkol", "ஆற்றுநீர்ப் பொருள்கோள்"), ("Kondukoottu Porulkol", "கொண்டுகூட்டுப் பொருள்கோள்"), ("Ethir Niralnirai Porulkol", "எதிர் நிரல்நிறைப் பொருள்கோள்")],
            "அன்பு pairs with பண்பு and அறன் pairs with பயன் in the same order — Murai Niralnirai Porulkol.",
            "அன்புக்குப் பண்பும், அறத்திற்குப் பயனும் எனச் சொற்கள் முறைமாறாமல் நேர்நேராகப் பொருள் கொள்ளப்படுவதால் இது முறை நிரல்நிறைப் பொருள்கோள்."
        ),
        (
            c10_5, t10_5,
            "In 'ஆலத்து மேல குவளை குளத்துள / வாலின் நெடிய குரங்கு', which Porulkol is used to rearrange words across lines?",
            "'ஆலத்து மேல குவளை குளத்துள / வாலின் நெடிய குரங்கு' என்ற பாடலில் உள்ள பொருள்கோள் எது?",
            "Kondukoottu Porulkol", "கொண்டுகூட்டுப் பொருள்கோள்",
            [("Aatruneer Porulkol", "ஆற்றுநீர்ப் பொருள்கோள்"), ("Niralnirai Porulkol", "நிரல்நிறைப் பொருள்கோள்"), ("Adimarimaatru Porulkol", "அடிமறிமாற்றுப் பொருள்கோள்")],
            "Words scattered across lines are brought together for sense (ஆலத்து மேல குரங்கு; குளத்துள குவளை) — Kondukoottu Porulkol.",
            "பல அடிகளில் சிதறிக்கிடக்கும் சொற்களைப் பொருளுக்கு ஏற்றவாறு ஒன்றோடு ஒன்று கூட்டிப் பொருள் கொள்வது கொண்டுகூட்டுப் பொருள்கோள்."
        ),
        (
            c10_1, t10_1,
            "In the three types of Mozhi (Thanimozhi, Thodarmozhi, Podhumozhi), which class does 'எட்டு' (Eight / Reach sesame) belong to?",
            "மூவகை மொழிகளில் 'எட்டு', 'வேங்கை', 'தாமரை' ஆகிய சொற்கள் எவ்வகை மொழி?",
            "Podhumozhi (Common word giving one meaning as a whole and another when split)", "பொதுமொழி",
            [("Thanimozhi", "தனிமொழி"), ("Thodarmozhi", "தொடர்மொழி"), ("Thirisoll", "திரிசொல்")],
            "எட்டு as a single word means '8'; split as எள் + து it means 'eat sesame'. Thus it is Podhumozhi.",
            "தனித்து நின்று ஒரு பொருளையும் (எட்டு = எண்), பிரிந்து நின்று வேறு பொருளையும் (எள் + து = எள்ளை உண்) தருவது பொதுமொழி."
        ),
        (
            c10_1, t10_1,
            "What is the difference between Thozhirpeyar (e.g., படித்தல்) and Vinaiyaalanaiyum Peyar (e.g., படித்தவர்)?",
            "தொழிற்பெயருக்கும் வினையாலணையும் பெயருக்கும் உள்ள முக்கிய வேறுபாடு என்ன?",
            "Thozhirpeyar does not show tense and occurs only in 3rd person; Vinaiyaalanaiyum Peyar shows tense and occurs in all 3 persons", "தொழிற்பெயர் காலம் காட்டாது, படர்க்கையில் மட்டும் வரும்; வினையாலணையும் பெயர் காலம் காட்டும், மூவிடத்திலும் வரும்",
            [("Thozhirpeyar refers to a person", "தொழிற்பெயர் கருத்தாவைக் குறிக்கும்"), ("Vinaiyaalanaiyum Peyar never shows tense", "வினையாலணையும் பெயர் காலம் காட்டாது"), ("Both occur only in 1st person", "இரண்டும் தன்மையில் மட்டுமே வரும்")],
            "Thozhirpeyar names the action itself (e.g., பாடுதல்); Vinaiyaalanaiyum Peyar names the doer of the action with tense (e.g., பாடியவள்).",
            "தொழிற்பெயர் தொழிலை மட்டுமே உணர்த்தும், காலம் காட்டாது; வினையாலணையும் பெயர் தொழிலைச் செய்த கருத்தாவைக் குறிக்கும், காலம் காட்டும்."
        ),
        (
            c10_4, t10_4,
            "Saying 'என் அம்மை வந்தாள்' while lovingly referring to a cow is an example of which Vazhuvamaithi (Accepted grammatical deviation)?",
            "பசுவைப் பார்த்து 'என் அம்மை வந்தாள்' என்று கூறுவது எவ்வகை வழுவமைதி?",
            "Thinai Vazhuvamaithi (Ahrinai treated as Uyarthinai out of affection)", "திணை வழுவமைதி",
            [("Paal Vazhuvamaithi", "பால் வழுவமைதி"), ("Kaala Vazhuvamaithi", "கால வழுவமைதி"), ("Ida Vazhuvamaithi", "இட வழுவமைதி")],
            "Treating a cow (Ahrinai) as Uyarthinai ('அம்மை வந்தாள்') due to affection is Thinai Vazhuvamaithi.",
            "அஃறிணையாகிய பசுவை உவப்பின் காரணமாக உயர்திணையாக 'என் அம்மை வந்தாள்' எனக் கூறுவது திணை வழுவமைதி."
        ),
        (
            c9_2, t9_2,
            "In 'அவன் பாடம் படித்துக் கொண்டிருக்கிறான்', which verb functions as the Mudalvinai (Main verb) and which as the Thunaivinai (Auxiliary verb)?",
            "'அவன் பாடம் படித்துக் கொண்டிருக்கிறான்' என்பதில் முதல்வினை மற்றும் துணைவினை முறையே எவை?",
            "படித்து (Main verb) and கொண்டிருக்கிறான் (Auxiliary verb)", "படித்து (முதல்வினை) மற்றும் கொண்டிருக்கிறான் (துணைவினை)",
            [("கொண்டிருக்கிறான் (Main) and படித்து (Auxiliary)", "கொண்டிருக்கிறான் (முதல்வினை) மற்றும் படித்து (துணைவினை)"), ("பாடம் (Main) and படித்து (Auxiliary)", "பாடம் (முதல்வினை) மற்றும் படித்து (துணைவினை)"), ("அவன் (Main) and பாடம் (Auxiliary)", "அவன் (முதல்வினை) மற்றும் பாடம் (துணைவினை)")],
            "In a compound verb, the first verb carries the core lexical meaning (முதல்வினை) while the following verb loses its literal sense to mark aspect/mood (துணைவினை).",
            "கூட்டுவினையில் முதலில் வரும் வினை சொற்பொருளைத் தரும் முதல்வினையாகவும், பின்னால் வரும் வினை இலக்கணப் பொருளைத் தரும் துணைவினையாகவும் செயல்படும்."
        ),
    ]
    return _build_section(rows)


# ============================================================================
# SECTION 3: PORUL, YAAPPU & ANI ILAKKANAM (பொருள், யாப்பு, அணி) - 55 Questions
# ============================================================================
def _porul_yaappu_ani_questions() -> list[dict]:
    c10_6 = "Agapporul Ilakkanam (அகப்பொருள் இலக்கணம்)"
    t10_6 = "Samacheer Kalvi Class 10 Tamil - Iyal 6: அகப்பொருள் இலக்கணம்"
    c10_7 = "Purapporul Ilakkanam (புறப்பொருள் இலக்கணம்)"
    t10_7 = "Samacheer Kalvi Class 10 Tamil - Iyal 7: புறப்பொருள் இலக்கணம்"
    c8_8 = "Yaappu Ilakkanam (யாப்பு இலக்கணம்)"
    t8_8 = "Samacheer Kalvi Class 8 Tamil - Iyal 8: யாப்பு இலக்கணம்"
    c10_8 = "Paavagai & Alagiduthal (பாவகை, அலகிடுதல்)"
    t10_8 = "Samacheer Kalvi Class 10 Tamil - Iyal 8: பாவகை, அலகிடுதல்"
    c7_7 = "Ani Ilakkanam (அணி இலக்கணம்)"
    t7_7 = "Samacheer Kalvi Class 7 Tamil - Iyal 7: அணி இலக்கணம்"
    c10_9 = "Anigal (அணிகள்)"
    t10_9 = "Samacheer Kalvi Class 10 Tamil - Iyal 9: அணிகள்"

    rows = [
        (
            c10_6, t10_6,
            "In Agapporul Ilakkanam, what constitutes Mutharporul (Primary elements)?",
            "அகப்பொருள் இலக்கணத்தில் 'முதற்பொருள்' எனப்படுபவை எவை?",
            "Land (Nilam) and Time (Pozhuthu)", "நிலமும் பொழுதும்",
            [("Deity, food, and animals", "தெய்வம், உணவு, விலங்கு"), ("Love themes (Urip-porul)", "உரிப்பொருள்"), ("Mountain and sea only", "மலையும் கடலும் மட்டும்")],
            "Mutharporul consists of Nilam (5 landscapes) and Pozhuthu (6 Perumpozhuthu + 6 Sirupozhuthu).",
            "நிலமும் பொழுதும் (பெரும்பொழுது, சிறுபொழுது) ஆகிய இரண்டும் முதற்பொருள் எனப்படும்."
        ),
        (
            c10_6, t10_6,
            "Match the five landscapes (Ainthinai) with their respective geographical terrains: Kurinji, Mullai, Marutham, Neithal, Paalai.",
            "குறிஞ்சி, முல்லை, மருதம், நெய்தல், பாலை ஆகிய ஐந்திணைகளுக்கு உரிய நிலங்கள் முறையே எவை?",
            "Mountain, Forest, Agricultural plain, Coastal/Sea, Dry/Arid land", "மலை, காடு, வயல், கடல், சுரம் (மணலும் மணல் சார்ந்த இடமும்)",
            [("Forest, Mountain, Sea, Plain, Desert", "காடு, மலை, கடல், வயல், பாலை"), ("Mountain, Plain, Forest, Sea, Desert", "மலை, வயல், காடு, கடல், சுரம்"), ("Sea, Mountain, Forest, Plain, Desert", "கடல், மலை, காடு, வயல், சுரம்")],
            "குறிஞ்சி-மலை, முல்லை-காடு, மருதம்-வயல், நெய்தல்-கடல், பாலை-சுரம் (மணலும் மணல் சார்ந்த இடமும்).",
            "குறிஞ்சி (மலையும் மலை சார்ந்த இடமும்), முல்லை (காடும் காடு சார்ந்த இடமும்), மருதம் (வயலும் வயல் சார்ந்த இடமும்), நெய்தல் (கடலும் கடல் சார்ந்த இடமும்), பாலை (சுரமும் சுரம் சார்ந்த இடமும்)."
        ),
        (
            c10_6, t10_6,
            "Which deities are associated with Kurinji, Mullai, Marutham, Neithal, and Paalai respectively?",
            "ஐந்திணைகளுக்குரிய தெய்வங்களின் சரியான வரிசை (குறிஞ்சி, முல்லை, மருதம், நெய்தல், பாலை) எது?",
            "Murugan, Thirumaal, Indiran, Varunan, Kotravai", "முருகன், திருமால், இந்திரன், வருணன், கொற்றவை",
            [("Thirumaal, Murugan, Varunan, Indiran, Kotravai", "திருமால், முருகன், வருணன், இந்திரன், கொற்றவை"), ("Murugan, Indiran, Thirumaal, Kotravai, Varunan", "முருகன், இந்திரன், திருமால், கொற்றவை, வருணன்"), ("Indiran, Murugan, Thirumaal, Varunan, Kotravai", "இந்திரன், முருகன், திருமால், வருணன், கொற்றவை")],
            "Kurinji-Murugan (சேயோன்), Mullai-Thirumaal (மாயோன்), Marutham-Indiran (வேந்தன்), Neithal-Varunan, Paalai-Kotravai.",
            "குறிஞ்சி-முருகன், முல்லை-திருமால், மருதம்-இந்திரன், நெய்தல்-வருணன், பாலை-கொற்றவை."
        ),
        (
            c10_6, t10_6,
            "Which Sirupozhuthu (Time of day) belongs to Kurinji Thinai?",
            "குறிஞ்சித் திணைக்குரிய சிறுபொழுது எது?",
            "Yaamam (Midnight: 10 PM – 2 AM)", "யாமம் (இரவு 10 – 2 மணி)",
            [("Maalai (Evening: 6 PM – 10 PM)", "மாலை"), ("Vaigarai (Pre-dawn: 2 AM – 6 AM)", "வைகறை"), ("Erpaadu (Late afternoon: 2 PM – 6 PM)", "எற்பாடு")],
            "Kurinji-Yaamam, Mullai-Maalai, Marutham-Vaigarai, Neithal-Erpaadu, Paalai-Nanpagal (10 AM – 2 PM).",
            "குறிஞ்சி-யாமம், முல்லை-மாலை, மருதம்-வைகறை, நெய்தல்-எற்பாடு, பாலை-நண்பகல்."
        ),
        (
            c10_6, t10_6,
            "What is the Sirupozhuthu (Time of day) for Neithal Thinai, and what does the term literally mean?",
            "நெய்தல் திணைக்குரிய சிறுபொழுது எது? அதன் பொருள் என்ன?",
            "Erpaadu (2 PM – 6 PM; 'El' = Sun, 'Paadu' = Setting)", "எற்பாடு (பிற்பகல் 2 – 6 மணி; எல் = ஞாயிறு, பாடு = மறையும் நேரம்)",
            [("Vaigarai (2 AM – 6 AM; Dawn)", "வைகறை (விடியற்காலை)"), ("Kaalai (6 AM – 10 AM; Morning)", "காலை"), ("Maalai (6 PM – 10 PM; Evening)", "மாலை")],
            "எற்பாடு = எல் (சூரியன்) + பாடு (மறைதல்), from 2 PM to 6 PM, assigned to Neithal Thinai.",
            "எல் (ஞாயிறு) + பாடு (மறையும் நேரம்) = எற்பாடு (பிற்பகல் 2 மணி முதல் 6 மணி வரை); இது நெய்தல் திணைக்குரிய சிறுபொழுது."
        ),
        (
            c10_6, t10_6,
            "Which Perumpozhuthu (Major season) corresponds to the Tamil months Aavani and Purattaasi?",
            "ஆவணி, புரட்டாசி ஆகிய தமிழ் மாதங்களுக்கு உரிய பெரும்பொழுது எது?",
            "Kaarkaalam (Rainy season)", "கார்காலம்",
            [("Koothirkaalam (Cool/Autumn season)", "கூதிர்காலம்"), ("Munpanikkaalam (Early dew)", "முன்பனிக்காலம்"), ("Ilavenirkaalam (Spring)", "இளவேனிற்காலம்")],
            "Kaarkaalam (ஆவணி, புரட்டாசி), Koothir (ஐப்பசி, கார்த்திகை), Munpani (மார்கழி, தை), Pinpani (மாசி, பங்குனி), Ilavenil (சித்திரை, வைகாசி), Muthuvenil (ஆனி, ஆடி).",
            "ஆவணி, புரட்டாசி - கார்காலம்; ஐப்பசி, கார்த்திகை - கூதிர்காலம்; மார்கழி, தை - முன்பனிக்காலம்."
        ),
        (
            c10_6, t10_6,
            "Which two Thinais are associated with ALL SIX Perumpozhuthu (seasons)?",
            "ஆறு பெரும்பொழுதுகளும் உரிய அகத்திணைகள் இரண்டும் எவை?",
            "Marutham and Neithal", "மருதம் மற்றும் நெய்தல்",
            [("Kurinji and Mullai", "குறிஞ்சி மற்றும் முல்லை"), ("Paalai and Kurinji", "பாலை மற்றும் குறிஞ்சி"), ("Mullai and Paalai", "முல்லை மற்றும் பாலை")],
            "Both Marutham and Neithal have all 6 Perumpozhuthu; Kurinji has Koothir & Munpani; Mullai has Kaar; Paalai has Ilavenil, Muthuvenil & Pinpani.",
            "மருதம் மற்றும் நெய்தல் ஆகிய இரு திணைகளுக்கும் ஆறு பெரும்பொழுதுகளும் உரியன."
        ),
        (
            c10_6, t10_6,
            "What are the flowers (Poo) and trees (Maram) of Kurinji Thinai?",
            "குறிஞ்சித் திணைக்குரிய பூக்கள் மற்றும் மரங்கள் எவை?",
            "Kurinji, Kaandhal (flowers); Agil, Vengai (trees)", "குறிஞ்சி, காந்தள் (பூ); அகில், வேங்கை (மரம்)",
            [("Mullai, Thondri; Konrai, Kaayaa", "முல்லை, தோன்றி; கொன்றை, காயா"), ("Sengazhuneer, Thaamarai; Kaanji, Marutham", "செங்கழுநீர், தாமரை; காஞ்சி, மருதம்"), ("Thaazhai, Neithal; Punnai, Gnaazhal", "தாழை, நெய்தல்; புன்னை, ஞாழல்")],
            "Kurinji Karupporul: Flowers — Kurinji, Kaandhal; Trees — Agil, Vengai; Animals — Tiger, Bear, Lion; Birds — Parrot, Peacock.",
            "குறிஞ்சித் திணையின் பூ: குறிஞ்சி, காந்தள்; மரம்: அகில், வேங்கை; பறவை: கிளி, மயில்; விலங்கு: புலி, கரடி, சிங்கம்."
        ),
        (
            c10_6, t10_6,
            "Which bird, animal, and musical Pan belong to Mullai Thinai?",
            "முல்லைத் திணைக்குரிய பறவை, விலங்கு மற்றும் பண் எவை?",
            "Wild fowl/Mayil, Rabbit/Deer, Sadhaari Pan", "காட்டுக்கோழி/மயில், முயல்/மான், சாதாரிப் பண்",
            [("Parrot, Tiger, Kurinji Pan", "கிளி, புலி, குறிஞ்சிப் பண்"), ("Heron, Buffalo, Marutha Pan", "நாரை, எருமை, மருதப் பண்"), ("Sea crow, Shark, Sevazhi Pan", "கடற்காகம், சுறா, செவ்வழிப் பண்")],
            "Mullai Karupporul: Bird — Kaattukkozhi, Mayil; Animal — Muyal, Maan, Puli; Pan — Sadhaari (முல்லைப்பண்).",
            "முல்லைத் திணையின் பறவை: காட்டுக்கோழி, மயில்; விலங்கு: முயல், மான்; பண்: முல்லைப்பண் (சாதாரி)."
        ),
        (
            c10_6, t10_6,
            "What is the Urip-porul (Core emotional theme) of each of the five Ainthinais: Kurinji, Mullai, Marutham, Neithal, Paalai?",
            "குறிஞ்சி, முல்லை, மருதம், நெய்தல், பாலை ஆகிய ஐந்திணைகளின் உரிப்பொருள்கள் முறையே யாவை?",
            "Punardhal, Iruththal, Oodal, Irangal, Piridhal", "புணர்தல், இருத்தல், ஊடல், இரங்கல், பிரிதல்",
            [("Piridhal, Punardhal, Iruththal, Oodal, Irangal", "பிரிதல், புணர்தல், இருத்தல், ஊடல், இரங்கல்"), ("Iruththal, Punardhal, Irangal, Oodal, Piridhal", "இருத்தல், புணர்தல், இரங்கல், ஊடல், பிரிதல்"), ("Oodal, Irangal, Punardhal, Piridhal, Iruththal", "ஊடல், இரங்கல், புணர்தல், பிரிதல், இருத்தல்")],
            "குறிஞ்சி - புணர்தல் (union), முல்லை - இருத்தல் (patient waiting), மருதம் - ஊடல் (lover's quarrel), நெய்தல் - இரங்கல் (pining/lament), பாலை - பிரிதல் (separation).",
            "குறிஞ்சி-புணர்தலும் புணர்தல் நிமித்தமும்; முல்லை-இருத்தலும் இருத்தல் நிமித்தமும்; மருதம்-ஊடலும் ஊடல் நிமித்தமும்; நெய்தல்-இரங்கலும் இரங்கல் நிமித்தமும்; பாலை-பிரிதலும் பிரிதல் நிமித்தமும்."
        ),
        (
            c10_7, t10_7,
            "How many Purathinai (External/Heroic themes) are classified in Purapporul Venba Maalai (Samacheer Class 10)?",
            "புறப்பொருள் வெண்பாமாலை கூறும் புறத்திணைகள் எத்தனை வகைப்படும்?",
            "12 Purathinais", "12 புறத்திணைகள்",
            [("7 Purathinais", "7 புறத்திணைகள்"), ("5 Purathinais", "5 புறத்திணைகள்"), ("10 Purathinais", "10 புறத்திணைகள்")],
            "The 12 Purathinais are Vetchi, Karandhai, Vanji, Kaanji, Nochchi, Uzhinjai, Thumbai, Vaagai, Paadaan, Podhuviyal, Kaikkilai, and Perunthinai.",
            "வெட்சி, கரந்தை, வஞ்சி, காஞ்சி, நொச்சி, உழிஞை, தும்பை, வாகை, பாடாண், பொதுவியல், கைக்கிளை, பெருந்திணை எனப் புறத்திணைகள் 12 வகைப்படும்."
        ),
        (
            c10_7, t10_7,
            "Capturing enemy cattle to protect them before war (ஆநிரை கவர்தல்) and rescuing those cattle (ஆநிரை மீட்டல்) correspond to which two Purathinais?",
            "ஆநிரை கவர்தல் மற்றும் ஆநிரை மீட்டல் ஆகியவை முறையே எத்திணைகள்?",
            "Vetchi and Karandhai", "வெட்சித் திணை மற்றும் கரந்தைத் திணை",
            [("Vanji and Kaanji", "வஞ்சி மற்றும் காஞ்சி"), ("Uzhinjai and Nochchi", "உழிஞை மற்றும் நொச்சி"), ("Thumbai and Vaagai", "தும்பை மற்றும் வாகை")],
            "Vetchi = capturing cattle; Karandhai = recovering the captured cattle.",
            "பகைவர் நாட்டு ஆநிரைகளைக் கவர்ந்து வருவது வெட்சித் திணை; அவற்றை மீட்டு வருவது கரந்தைத் திணை."
        ),
        (
            c10_7, t10_7,
            "Which Purathinai describes invading an enemy's territory (மண்ணாசை கருதிப் படையெடுத்தல்) and which describes defending one's land?",
            "மண்ணாசை கருதிப் பகைவர் நாட்டைக் கைப்பற்றப் படையெடுப்பதும், அதனைத் தடுத்து எதிர்த்துப் போரிடுவதும் முறையே எத்திணைகள்?",
            "Vanji and Kaanji", "வஞ்சித் திணை மற்றும் காஞ்சித் திணை",
            [("Vetchi and Karandhai", "வெட்சி மற்றும் கரந்தை"), ("Uzhinjai and Nochchi", "உழிஞை மற்றும் நொச்சி"), ("Thumbai and Vaagai", "தும்பை மற்றும் வாகை")],
            "Vanji = marching to conquer land; Kaanji = opposing the invader to defend one's land.",
            "மண்ணாசை கருதிப் படையெடுப்பது வஞ்சித் திணை; நாட்டைக் காக்க எதிர்த்துப் போரிடுவது காஞ்சித் திணை."
        ),
        (
            c10_7, t10_7,
            "Besieging an enemy fort (மதிலை வளைத்தல்) and defending the fort from within (மதிலைக் காத்தல்) are which two Purathinais?",
            "பகைவரின் மதிலை வளைத்து முற்றுகையிடுதலும், உள்ளிருந்து மதிலைக் காத்தலும் முறையே எத்திணைகள்?",
            "Uzhinjai and Nochchi", "உழிஞைத் திணை மற்றும் நொச்சித் திணை",
            [("Nochchi and Uzhinjai", "நொச்சி மற்றும் உழிஞை"), ("Vanji and Kaanji", "வஞ்சி மற்றும் காஞ்சி"), ("Thumbai and Vaagai", "தும்பை மற்றும் வாகை")],
            "Uzhinjai = besieging the enemy's fort; Nochchi = defending one's own fort from inside.",
            "பகைவர் கோட்டையை முற்றுகையிடுவது உழிஞைத் திணை; தன் கோட்டையைக் காத்துப் போரிடுவது நொச்சித் திணை."
        ),
        (
            c10_7, t10_7,
            "Fighting on an open battlefield purely to prove valour (வலிமையை நிலைநாட்டப் போரிடுதல்) and celebrating victory are:",
            "பகைவேந்தர் இருவரும் வலிமையே பெரிது என எதிர்த்துப் போரிடுவதும், வெற்றி பெற்ற மன்னனைப் புகழ்வதும் முறையே எத்திணைகள்?",
            "Thumbai and Vaagai", "தும்பைத் திணை மற்றும் வாகைத் திணை",
            [("Vaagai and Paadaan", "வாகை மற்றும் பாடாண்"), ("Vetchi and Vanji", "வெட்சி மற்றும் வஞ்சி"), ("Paadaan and Podhuviyal", "பாடாண் மற்றும் பொதுவியல்")],
            "Thumbai = fierce pitched battle for valour; Vaagai = triumph/victory celebration.",
            "வலிமையை நிலைநாட்ட இரு வேந்தரும் போரிடுவது தும்பைத் திணை; வெற்றி பெற்றவர் வாகைப்பூ சூடி மகிழ்வது வாகைத் திணை."
        ),
        (
            c10_7, t10_7,
            "Praising the education, valour, wealth, fame, and charity of a worthy male patron (பாடு + ஆண் + திணை) is called:",
            "பாடுவதற்குத் தகுதியுடைய ஆண்மகனின் கல்வி, வீரம், செல்வம், புகழ், கருணை ஆகியவற்றைப் போற்றிப் பாடுவது எத்திணை?",
            "Paadaan Thinai", "பாடாண் திணை",
            [("Podhuviyal Thinai", "பொதுவியல் திணை"), ("Vaagai Thinai", "வாகைத் திணை"), ("Kaikkilai Thinai", "கைக்கிளைத் திணை")],
            "Paadaan Thinai (பாடு + ஆண் + திணை) praises the noble qualities and munificence of a patron/king.",
            "பாடாண் திணை (பாடு + ஆண் + திணை) என்பது ஒருவரின் வீரம், கொடை, புகழ் ஆகியவற்றைப் போற்றிப் பாடுவதாகும்."
        ),
        (
            c10_7, t10_7,
            "What do Kaikkilai and Perunthinai represent in Purapporul?",
            "கைக்கிளை மற்றும் பெருந்திணை ஆகியவை முறையே எவற்றைக் குறிக்கின்றன?",
            "One-sided love (Oru-thalai Kaamam) and Mismatched love (Porunthaa Kaamam)", "ஒருதலைக் காமம் மற்றும் பொருந்தாக் காமம்",
            [("Mutual love and Heroic war", "ஒத்த அன்பு மற்றும் போர்"), ("Victory and Defeat", "வெற்றி மற்றும் தோல்வி"), ("Charity and Renunciation", "கொடை மற்றும் துறவு")],
            "Kaikkilai is one-sided love (ஒருதலைக் காமம்); Perunthinai is mismatched/unequal love (பொருந்தாக் காமம்).",
            "கைக்கிளை என்பது ஒருதலைக் காமம்; பெருந்திணை என்பது பொருந்தாக் காமம்."
        ),
        (
            c8_8, t8_8,
            "How many components (Uruppugal) does Yaappu Ilakkanam (Tamil Prosody) have?",
            "யாப்பிலக்கணத்தின் உறுப்புகள் மொத்தம் எத்தனை?",
            "6 (Ezhuththu, Asai, Seer, Thalai, Adi, Thodai)", "6 (எழுத்து, அசை, சீர், தளை, அடி, தொடை)",
            [("5 (Ezhuththu, Sol, Porul, Yaappu, Ani)", "5 (எழுத்து, சொல், பொருள், யாப்பு, அணி)"), ("4 (Asai, Seer, Adi, Thodai)", "4 (அசை, சீர், அடி, தொடை)"), ("8 components", "8 உறுப்புகள்")],
            "The 6 elements of Tamil prosody are Ezhuththu, Asai, Seer, Thalai, Adi, and Thodai.",
            "எழுத்து, அசை, சீர், தளை, அடி, தொடை ஆகிய ஆறும் யாப்பின் உறுப்புகள் ஆகும்."
        ),
        (
            c8_8, t8_8,
            "Which of the following patterns defines a Nerasai (நேரசை)?",
            "பின்வருவனவற்றுள் நேரசைக்குரிய இலக்கணம் எது?",
            "Single short (குறில்), single short + consonant (குறில் ஒற்று), single long (நெடில்), or single long + consonant (நெடில் ஒற்று)", "குறில் தனித்து, குறில் ஒற்று, நெடில் தனித்து, நெடில் ஒற்று",
            [("Two shorts (இருகுறில்) or short + long", "இருகுறில் அல்லது குறில் நெடில்"), ("Two longs (இருநெடில்)", "இருநெடில்"), ("Consonant alone", "ஒற்று மட்டும்")],
            "Nerasai has 4 patterns: குறில் (க), குறில்+ஒற்று (கல்), நெடில் (கா), நெடில்+ஒற்று (கால்).",
            "குறில் தனித்து, குறில் ஒற்றடுத்து, நெடில் தனித்து, நெடில் ஒற்றடுத்து வருவது நேரசை எனப்படும்."
        ),
        (
            c8_8, t8_8,
            "Which of the following patterns defines a Niraisai (நிரையசை)?",
            "நிரையசை எவ்வாறு அமையும்?",
            "Two shorts (இருகுறில்), two shorts + consonant, short + long (குறில் நெடில்), or short + long + consonant", "இருகுறில், இருகுறில் ஒற்று, குறில் நெடில், குறில் நெடில் ஒற்று",
            [("Long + short", "நெடில் குறில்"), ("Single short or single long", "தனிக்குறில் அல்லது தனிநெடில்"), ("Three shorts only", "மூன்று குறில் மட்டும்")],
            "Niraisai has 4 patterns: இருகுறில் (பட), இருகுறில்+ஒற்று (படம்), குறில்+நெடில் (படா), குறில்+நெடில்+ஒற்று (படாம்).",
            "இருகுறில், இருகுறில் ஒற்று, குறில் நெடில், குறில் நெடில் ஒற்று என நான்கு வகைகளில் நிரையசை அமையும்."
        ),
        (
            c10_8, t10_8,
            "What are the four Vaaypaadu (formula names) for Eerasai Seer (Two-syllable metrical feet)?",
            "ஈரசைச் சீர்களுக்குரிய நான்கு வாய்பாடுகள் யாவை?",
            "Themaa, Pulimaa, Koovilam, Karuvilam", "தேமா, புளிமா, கூவிளம், கருவிளம்",
            [("Naal, Malar, Kaasu, Pirappu", "நாள், மலர், காசு, பிறப்பு"), ("Themaangai, Pulimaangai, Koovilangaai, Karuvilangaai", "தேமாங்காய், புளிமாங்காய், கூவிளங்காய், கருவிளங்காய்"), ("Venpaa, Aasiriyappaa, Kalippaa, Vanjippaa", "வெண்பா, ஆசிரியப்பா, கலிப்பா, வஞ்சிப்பா")],
            "நேர்+நேர் = தேமா; நிரை+நேர் = புளிமா; நேர்+நிரை = கூவிளம்; நிரை+நிரை = கருவிளம்.",
            "நேர்+நேர்=தேமா, நிரை+நேர்=புளிமா, நேர்+நிரை=கூவிளம், நிரை+நிரை=கருவிளம் ஆகியவை ஈரசைச் சீர்கள் (இயற்சீர்கள்)."
        ),
        (
            c10_8, t10_8,
            "What are the four Orasai Seer (Final foot of a Thirukkural) Vaaypaadu names?",
            "திருக்குறளின் ஈற்றுச்சீருக்குப் பயன்படும் ஓரசைச் சீர் வாய்பாடுகள் நான்கும் எவை?",
            "Naal (நேர்), Malar (நிரை), Kaasu (நேர்பு), Pirappu (நிரைபு)", "நாள் (நேர்), மலர் (நிரை), காசு (நேர்பு), பிறப்பு (நிரைபு)",
            [("Themaa, Pulimaa, Koovilam, Karuvilam", "தேமா, புளிமா, கூவிளம், கருவிளம்"), ("Kaai, Kani, Poo, Nizhal", "காய், கனி, பூ, நிழல்"), ("Kural, Sindhu, Alavu, Nedil", "குறள், சிந்து, அளவு, நெடில்")],
            "Every Venpaa (including Thirukkural) ends in an Orasai Seer: நாள், மலர், காசு, or பிறப்பு.",
            "வெண்பாவின் இறுதிச்சீர் நாள் (நேர்), மலர் (நிரை), காசு (நேர்பு), பிறப்பு (நிரைபு) என்ற ஓரசைச் சீர் வாய்பாட்டில் முடியும்."
        ),
        (
            c10_8, t10_8,
            "Scan (Alagidu) the word 'கற்க' (Karka) into Asai and identify its Vaaypaadu.",
            "'கற்க' என்ற சீரை அலகிட்டு வாய்பாடு காண்க.",
            "கற் (நேர்) + க (நேர்) = தேமா", "கற் (நேர்) + க (நேர்) = தேமா",
            [("கற் (நிரை) + க (நேர்) = புளிமா", "கற் (நிரை) + க (நேர்) = புளிமா"), ("க (நேர்) + ற்க (நிரை) = கூவிளம்", "க (நேர்) + ற்க (நிரை) = கூவிளம்"), ("கற்க (நிரை) = மலர்", "கற்க (நிரை) = மலர்")],
            "கற் (குறில்+ஒற்று = நேர்) + க (குறில் = நேர்) -> நேர் + நேர் = தேமா.",
            "கற் (நேர்) + க (நேர்) = தேமா."
        ),
        (
            c10_8, t10_8,
            "Scan the word 'உலகத்து' (Ulagaththu) into Asai and identify its Vaaypaadu.",
            "'உலகத்து' என்ற சீரின் அசை மற்றும் வாய்பாடு எது?",
            "உல (நிரை) + கத் (நேர்) + து (நேர்) = புளிமாங்காய்", "உல (நிரை) + கத் (நேர்) + து (நேர்) = புளிமாங்காய்",
            [("உல (நிரை) + கத்து (நிரை) = கருவிளம்", "உல (நிரை) + கத்து (நிரை) = கருவிளம்"), ("உ (நேர்) + லகத் (நிரை) + து (நேர்) = கூவிளங்காய்", "உ (நேர்) + லகத் (நிரை) + து (நேர்) = கூவிளங்காய்"), ("உல (நிரை) + கத் (நேர்) = புளிமா", "உல (நிரை) + கத் (நேர்) = புளிமா")],
            "உல (இருகுறில் = நிரை) + கத் (குறில் ஒற்று = நேர்) + து (குறில் = நேர்) = நிரை + நேர் + நேர் = புளிமாங்காய்.",
            "உல (நிரை) + கத் (நேர்) + து (நேர்) = புளிமாங்காய் (காய்ச்சீர்)."
        ),
        (
            c8_8, t8_8,
            "How many types of Adi (Poetic lines based on number of Seer) are there in Tamil prosody?",
            "சீர்களின் எண்ணிக்கையைக் கொண்டு அடி எத்தனை வகைப்படும்?",
            "5 types (Kuraladi, Sindhadai, Alavadi, Nediladi, Kazhinediladi)", "5 வகை (குறளடி, சிந்தடி, அளவடி, நெடிலடி, கழிநெடிலடி)",
            [("4 types", "4 வகை"), ("6 types", "6 வகை"), ("7 types", "7 வகை")],
            "2 Seer = குறளடி, 3 = சிந்தடி, 4 = அளவடி (நேரடி), 5 = நெடிலடி, 6 or more = கழிநெடிலடி.",
            "இரு சீர் - குறளடி, முச்சீர் - சிந்தடி, நாற்சீர் - அளவடி, ஐஞ்சீர் - நெடிலடி, ஆறும் அதற்கு மேலும் - கழிநெடிலடி."
        ),
        (
            c8_8, t8_8,
            "Matching the FIRST letter of words/lines is called Monai; what is matching the SECOND letter called?",
            "அடிகளிலோ சீர்களிலோ முதல் எழுத்து ஒன்றி வருவது மோனை எனில், இரண்டாம் எழுத்து ஒன்றி வருவது எவ்வாறு அழைக்கப்படும்?",
            "Ethugai (Rhyme on the 2nd letter)", "எதுகை",
            [("Iyaibu (End rhyme)", "இயைபு"), ("Muran (Antithesis)", "முரண்"), ("Andhaadhi", "அந்தாதி")],
            "First letter match = மோனை; second letter match (with equal first-letter vowel length) = எதுகை; final letter/syllable match = இயைபு; opposite words = முரண்.",
            "முதல் எழுத்து ஒன்றி வருவது மோனை; இரண்டாம் எழுத்து ஒன்றி வருவது எதுகை; இறுதி எழுத்து/சீர் ஒன்றி வருவது இயைபு."
        ),
        (
            c10_8, t10_8,
            "Match the four major Paavagai (Metres) with their characteristic Osai (Rhythm): Venpaa, Aasiriyappaa, Kalippaa, Vanjippaa.",
            "வெண்பா, ஆசிரியப்பா, கலிப்பா, வஞ்சிப்பா ஆகிய நால்வகைப் பாக்களுக்குரிய ஓசைகள் முறையே எவை?",
            "Seppalosai, Agavalosai, Thullalosai, Thoongalosai", "செப்பலோசை, அகவலோசை, துள்ளலோசை, தூங்கலோசை",
            [("Agaval, Seppal, Thoongal, Thullal", "அகவல், செப்பல், தூங்கல், துள்ளல்"), ("Thullal, Seppal, Agaval, Thoongal", "துள்ளல், செப்பல், அகவல், தூங்கல்"), ("Seppal, Thullal, Agaval, Thoongal", "செப்பல், துள்ளல், அகவல், தூங்கல்")],
            "வெண்பா - செப்பலோசை; ஆசிரியப்பா - அகவலோசை; கலிப்பா - துள்ளலோசை; வஞ்சிப்பா - தூங்கலோசை.",
            "வெண்பா - செப்பலோசை, ஆசிரியப்பா - அகவலோசை, கலிப்பா - துள்ளலோசை, வஞ்சிப்பா - தூங்கலோசை."
        ),
        (
            c10_8, t10_8,
            "Which metre (Paa) is used in Thirukkural and Naladiyar?",
            "திருக்குறள் மற்றும் நாலடியார் ஆகிய நூல்கள் எவ்வகைப் பாவால் இயற்றப்பட்டவை?",
            "Venpaa (Kural Venpaa & Nerisai Venpaa)", "வெண்பா (குறள் வெண்பா மற்றும் நேரிசை வெண்பா)",
            [("Aasiriyappaa", "ஆசிரியப்பா"), ("Kalippaa", "கலிப்பா"), ("Vanjippaa", "வஞ்சிப்பா")],
            "Thirukkural is composed in 2-line Kural Venpaa; Naladiyar is composed in 4-line Venpaa.",
            "திருக்குறள் ஈரடி குறள் வெண்பாவாலும், நாலடியார் நான்கடி வெண்பாவாலும் இயற்றப்பட்டவை."
        ),
        (
            c10_8, t10_8,
            "Which metre (Paa) is predominantly used in Sangam classics like Ettuthogai, Paththuppaattu, and Silappathikaaram?",
            "சங்க இலக்கியங்களான எட்டுத்தொகை, பத்துப்பாட்டு மற்றும் சிலப்பதிகாரம் ஆகியவற்றில் மிகுதியாகப் பயின்றுவரும் பாவகை எது?",
            "Aasiriyappaa (Agavarpaa)", "ஆசிரியப்பா (அகவற்பா)",
            [("Venpaa", "வெண்பா"), ("Kalippaa", "கலிப்பா"), ("Vanjippaa", "வஞ்சிப்பா")],
            "Aasiriyappaa (Agavarpaa) is the primary metre of Sangam poetry and Silappathikaaram.",
            "சங்க இலக்கியங்களிலும் காப்பியங்களிலும் மிகுதியாகப் பயின்றுவரும் பாவகை ஆசிரியப்பா (அகவற்பா)."
        ),
        (
            c10_8, t10_8,
            "What is the minimum and maximum line count of a Venpaa and an Aasiriyappaa?",
            "வெண்பா மற்றும் ஆசிரியப்பாவின் சிற்றெல்லை (குறைந்தபட்ச அடிகள்) முறையே எத்தனை?",
            "Venpaa: 2 lines; Aasiriyappaa: 3 lines", "வெண்பா: 2 அடிகள்; ஆசிரியப்பா: 3 அடிகள்",
            [("Venpaa: 4 lines; Aasiriyappaa: 2 lines", "வெண்பா: 4 அடிகள்; ஆசிரியப்பா: 2 அடிகள்"), ("Venpaa: 3 lines; Aasiriyappaa: 4 lines", "வெண்பா: 3 அடிகள்; ஆசிரியப்பா: 4 அடிகள்"), ("Both have 4 lines minimum", "இரண்டிற்கும் 4 அடிகள்")],
            "Venpaa has a minimum of 2 lines (Kural Venpaa); Aasiriyappaa has a minimum of 3 lines and no upper limit.",
            "வெண்பாவின் சிற்றெல்லை 2 அடிகள்; ஆசிரியப்பாவின் சிற்றெல்லை 3 அடிகள், பேரெல்லை பாடுவோர் உள்ளத்திற்கு ஏற்ப அமையும்."
        ),
        (
            c7_7, t7_7,
            "In 'மலர் போன்ற முகம்' (Face like a flower), what are the three components: மலர், முகம், and போன்ற?",
            "'மலர் போன்ற முகம்' என்பதில் மலர், முகம், போன்ற ஆகியவை முறையே எவ்வாறு அழைக்கப்படும்?",
            "Uvamam (Upamanam), Uvameyam, Uvama Urubu", "உவமை (உவமானம்), உவமேயம், உவம உருபு",
            [("Uvameyam, Uvamam, Uvama Urubu", "உவமேயம், உவமை, உவம உருபு"), ("Porul, Ani, Urubu", "பொருள், அணி, உருபு"), ("Uruvagam, Uvamam, Payan", "உருவகம், உவமை, பயன்")],
            "The standard of comparison (மலர்) is Uvamam; the object compared (முகம்) is Uvameyam; the link word (போன்ற) is Uvama Urubu.",
            "ஒப்பிடப்படும் சிறந்த பொருள் (மலர்) உவமை; விளக்கப்படும் பொருள் (முகம்) உவமேயம்; இணைக்கும் சொல் (போன்ற) உவம உருபு."
        ),
        (
            c7_7, t7_7,
            "Which Ani (Figure of speech) is present in the Thirukkural 'தொட்டனைத் தூறும் மணற்கேணி மாந்தர்க்குக் / கற்றனைத் தூறும் அறிவு'?",
            "'தொட்டனைத் தூறும் மணற்கேணி மாந்தர்க்குக் / கற்றனைத் தூறும் அறிவு' என்ற குறளில் பயின்றுவரும் அணி எது?",
            "Eduththukkaattu Uvamai Ani (Implicit simile without Uvama Urubu)", "எடுத்துக்காட்டு உவமையணி",
            [("Uvamai Ani (Explicit simile)", "உவமையணி"), ("Uruvaga Ani (Metaphor)", "உருவக அணி"), ("Vezhumai Ani", "வேற்றுமை அணி")],
            "The simile (digging a sand well) and the subject (learning increases wisdom) are stated without an explicit Uvama Urubu like 'போல' — Eduththukkaattu Uvamai Ani.",
            "உவமை ஒரு தொடராகவும் உவமேயம் ஒரு தொடராகவும் வந்து இடையில் 'போல' என்னும் உவம உருபு மறைந்து வருவது எடுத்துக்காட்டு உவமையணி."
        ),
        (
            c7_7, t7_7,
            "When an imaginary/non-existent entity in nature is used as a simile (e.g., 'மழை பொய்த்த வானம் போல / கொம்பு முளைத்த குதிரை போல'), what Ani is it?",
            "உலகில் இல்லாத ஒன்றை உவமையாகக் கூறுவது எவ்வகை அணி?",
            "Ilporul Uvamai Ani", "இல்பொருள் உவமையணி",
            [("Eduththukkaattu Uvamai Ani", "எடுத்துக்காட்டு உவமையணி"), ("Tharkurippetra Ani", "தற்குறிப்பேற்ற அணி"), ("Thanmai Ani", "தன்மையணி")],
            "Comparing something to a non-existent thing (e.g., 'காளை கொம்பு முளைத்த குதிரை போல', 'அன்பிலார் எலும்பில் உயிர்போல') is Ilporul Uvamai Ani.",
            "உலகில் இல்லாத பொருளை உவமையாகக் கூறுவது இல்பொருள் உவமையணி எனப்படும்."
        ),
        (
            c7_7, t7_7,
            "In 'வையம் தகளியா வார்கடலே நெய்யாக / வெய்ய கதிரோன் விளக்காக', which Ani is used?",
            "'வையம் தகளியா வார்கடலே நெய்யாக / வெய்ய கதிரோன் விளக்காக' என்ற பாடலில் பயின்றுவரும் அணி எது?",
            "Uruvaga Ani (Metaphor)", "உருவக அணி",
            [("Uvamai Ani", "உவமையணி"), ("Theevaga Ani", "தீவக அணி"), ("Niralnirai Ani", "நிரல்நிறை அணி")],
            "Earth is directly identified as the lamp-bowl, ocean as ghee, and sun as the flame (Uvameyam first, Uvamam second) — Uruvaga Ani.",
            "உவமேயத்தை (வையம், கடல், கதிரோன்) முன்னும் உவமையைப் (தகளி, நெய், விளக்கு) பின்னும் வைத்து இரண்டையும் ஒன்றாகக் கூறுவது உருவக அணி."
        ),
        (
            c7_7, t7_7,
            "In 'பிறவிப் பெருங்கடல் நீந்துவர் நீந்தார் / இறைவன் அடிசேரா தார்', which Ani is used?",
            "'பிறவிப் பெருங்கடல் நீந்துவர் நீந்தார் / இறைவன் அடிசேரா தார்' என்ற குறளில் பயின்றுவரும் அணி எது?",
            "Egadhesa Uruvaga Ani (Partial metaphor)", "ஏகதேச உருவக அணி",
            [("Murru Uruvaga Ani", "முற்று உருவக அணி"), ("Uvamai Ani", "உவமையணி"), ("Pirithumozhithal Ani", "பிறிதுமொழிதல் அணி")],
            "Life/birth is metaphorized as a 'great ocean' (பிறவிப் பெருங்கடல்), while God's feet are not explicitly metaphorized as a 'boat' — hence Egadhesa (partial) Uruvaga Ani.",
            "இரு பொருள்களில் ஒன்றை மட்டும் உருவகப்படுத்தி (பிறவி - கடல்), அதனோடு தொடர்புடைய மற்றொன்றை (இறைவன் அடி - தெப்பம்) உருவகப்படுத்தாமல் விடுவது ஏகதேச உருவக அணி."
        ),
        (
            c10_9, t10_9,
            "In Silappathikaaram, 'போருழந் தெடுத்த ஆரெயில் நெடுங்கொடி / வாரல் என்பனபோல் மறித்துக் கைகாட்ட', which Ani is illustrated?",
            "மதுரைக் கோட்டைக் கொடிகள் காற்றில் அசைவதைக் கண்ணகி கோவலனை 'வராதே' எனத் தடுப்பதுபோலக் கவிஞர் கற்பித்துக் கூறுவது எவ்வகை அணி?",
            "Tharkurippetra Ani (Pathetic fallacy / Poetic attribution of intention)", "தற்குறிப்பேற்ற அணி",
            [("Iyalbu Navirchi Ani", "இயல்பு நவிற்சி அணி"), ("Uruvaga Ani", "உருவக அணி"), ("Vezhumai Ani", "வேற்றுமை அணி")],
            "Attributing the poet's own imaginative intention to a natural event (flags fluttering in the wind) is Tharkurippetra Ani.",
            "இயல்பாய் நிகழும் நிகழ்ச்சியின் மீது கவிஞர் தம் குறிப்பை (கற்பனையை) ஏற்றிக் கூறுவது தற்குறிப்பேற்ற அணி."
        ),
        (
            c10_9, t10_9,
            "In which Ani does a single word placed in one spot illuminate (connect to) multiple words in the verse, like a lamp in a room?",
            "செய்யுளில் ஓரிடத்தில் நின்ற ஒரு சொல், பல இடங்களில் உள்ள சொற்களோடு சென்று பொருந்திப் பொருள் விளக்குவது எவ்வகை அணி?",
            "Theevaga Ani (Lamp figure of speech)", "தீவக அணி",
            [("Niralnirai Ani", "நிரல்நிறை அணி"), ("Vezhumai Ani", "வேற்றுமை அணி"), ("Pinvarunilai Ani", "பின்வருநிலையணி")],
            "'Theevagam' means lamp; just as a lamp illuminates all corners, a single verb/word connects to several phrases (e.g., சேந்தன வேந்தன் திருநெடுங்கண்...).",
            "தீவகம் என்றால் விளக்கு என்று பொருள்; ஓரிடத்தில் நின்ற சொல் பல சொற்களோடு சேர்ந்து பொருள் தருவது தீவக அணி (முதல்நிலை, இடைநிலை, கடைநிலை என 3 வகை)."
        ),
        (
            c10_9, t10_9,
            "Which Ani is used in 'தீயினால் சுட்டபுண் உள்ளாறும் ஆறாதே / நாவினால் சுட்ட வடு'?",
            "'தீயினால் சுட்டபுண் உள்ளாறும் ஆறாதே / நாவினால் சுட்ட வடு' என்ற குறளில் பயின்றுவரும் அணி எது?",
            "Vezhumai Ani (Contrast figure of speech)", "வேற்றுமை அணி",
            [("Uvamai Ani", "உவமையணி"), ("Theevaga Ani", "தீவக அணி"), ("Sollporul Pinvarunilai Ani", "சொற்பொருள் பின்வருநிலையணி")],
            "First both fire and harsh tongue are likened (both burn), then contrasted (fire wound heals, tongue scar never heals) — Vezhumai Ani.",
            "இரு பொருள்களுக்கு இடையே உள்ள ஒற்றுமையைக் கூறிப் பின்னர் அவற்றை வேறுபடுத்திக் காட்டுவது வேற்றுமை அணி."
        ),
        (
            c10_9, t10_9,
            "When a single word or verse yields TWO distinct meanings (pun/paronomasia, e.g., Kalamega Pulavar's verses on பாம்பும் எள்ளும் / ஆழியும் குதிரையும்), what Ani is it?",
            "ஒரு சொல் அல்லது தொடர் இரு பொருள் தருமாறு அமைவது (எ.கா: காளமேகப் புலவர் பாடல்கள்) எவ்வகை அணி?",
            "Iratturamozhithal Ani (Siledai)", "இரட்டுறமொழிதல் அணி (சிலேடை)",
            [("Vanjappugazhchi Ani", "வஞ்சப்புகழ்ச்சி அணி"), ("Pirithumozhithal Ani", "பிறிதுமொழிதல் அணி"), ("Niralnirai Ani", "நிரல்நிறை அணி")],
            "Iratturamozhithal (Siledai) conveys two separate meanings from the same phrase/poem; it has 2 types: செம்மொழிச் சிலேடை and பிரிமொழிச் சிலேடை.",
            "ஒரு சொல் அல்லது தொடர் இருபொருள் பட அமைவது இரட்டுறமொழிதல் அணி (சிலேடை அணி)."
        ),
        (
            c10_9, t10_9,
            "In 'எல்லா விளக்கும் விளக்கல்ல சான்றோர்க்குப் / பொய்யா விளக்கே விளக்கு', which Ani is present?",
            "'எல்லா விளக்கும் விளக்கல்ல சான்றோர்க்குப் / பொய்யா விளக்கே விளக்கு' என்ற குறளில் பயின்றுவரும் அணி எது?",
            "Sollporul Pinvarunilai Ani", "சொற்பொருள் பின்வருநிலையணி",
            [("Sol Pinvarunilai Ani", "சொல் பின்வருநிலையணி"), ("Porul Pinvarunilai Ani", "பொருள் பின்வருநிலையணி"), ("Uruvaga Ani", "உருவக அணி")],
            "The word 'விளக்கு' repeats multiple times with the SAME meaning ('lamp/light'), which is Sollporul Pinvarunilai Ani.",
            "செய்யுளில் முன்னர் வந்த சொல் மீண்டும் மீண்டும் வந்து அதே பொருளைத் தருவது சொற்பொருள் பின்வருநிலையணி."
        ),
        (
            c10_9, t10_9,
            "In 'துப்பார்க்குத் துப்பாய துப்பாக்கித் துப்பார்க்குத் / துப்பாய தூஉம் மழை', which Ani is present?",
            "'துப்பார்க்குத் துப்பாய துப்பாக்கித் துப்பார்க்குத் / துப்பாய தூஉம் மழை' என்ற குறளில் உள்ள அணி எது?",
            "Sol Pinvarunilai Ani", "சொல் பின்வருநிலையணி",
            [("Sollporul Pinvarunilai Ani", "சொற்பொருள் பின்வருநிலையணி"), ("Porul Pinvarunilai Ani", "பொருள் பின்வருநிலையணி"), ("Uvamai Ani", "உவமையணி")],
            "The word 'துப்பு' repeats with DIFFERENT meanings (food, good/enjoyable, drinking water) — Sol Pinvarunilai Ani.",
            "வந்த சொல்லே மீண்டும் மீண்டும் வந்து வெவ்வேறு பொருளைத் தருவது சொல் பின்வருநிலையணி."
        ),
        (
            c10_9, t10_9,
            "In 'தேவர் அனையர் கயவர் அவருந்தாம் / மேவன செய்தொழுக லான்' (Base men are like gods because they too do whatever they please), which Ani is used?",
            "'தேவர் அனையர் கயவர் அவருந்தாம் / மேவன செய்தொழுக லான்' என்ற குறளில் பயின்றுவரும் அணி எது?",
            "Vanjappugazhchi Ani (Sarcastic praise / Irony)", "வஞ்சப்புகழ்ச்சி அணி",
            [("Uvamai Ani", "உவமையணி"), ("Thanmai Ani", "தன்மையணி"), ("Theevaga Ani", "தீவக அணி")],
            "Appearing to praise bad people (comparing them to gods) while actually condemning them is Vanjappugazhchi Ani.",
            "புகழ்வது போலப் பழிப்பதும், பழிப்பது போலப் புகழ்வதும் வஞ்சப்புகழ்ச்சி அணி எனப்படும்."
        ),
        (
            c10_9, t10_9,
            "In 'பீலிபெய் சாகாடும் அச்சிறும் அப்பண்டம் / சால மிகுத்துப் பெயின்', which Ani states only the simile and leaves the reader to infer the real meaning?",
            "'பீலிபெய் சாகாடும் அச்சிறும் அப்பண்டம் / சால மிகுத்துப் பெயின்' என்ற குறளில் பயின்றுவரும் அணி எது?",
            "Pirithumozhithal Ani (Allegory)", "பிறிதுமொழிதல் அணி",
            [("Eduththukkaattu Uvamai Ani", "எடுத்துக்காட்டு உவமையணி"), ("Uruvaga Ani", "உருவக அணி"), ("Vezhumai Ani", "வேற்றுமை அணி")],
            "Stating only the example (even light peacock feathers break a cart's axle if overloaded) to imply a moral (even weak foes united can defeat a king) is Pirithumozhithal Ani.",
            "உவமையை மட்டும் கூறி, அதன் மூலம் கூற வந்த பொருளைப் பெற வைப்பது பிறிதுமொழிதல் அணி."
        ),
        (
            c10_9, t10_9,
            "Describing an object or event exactly as it is in nature without exaggeration (e.g., 'உள்ளதை உள்ளவாறு கூறுதல்') is called:",
            "எவ்வகைப் பொருளின் இயல்பையும் உள்ளதை உள்ளவாறு அழகுபடக் கூறுவது எவ்வகை அணி?",
            "Thanmai Navirchi Ani (Iyalbu Navirchi Ani)", "தன்மை நவிற்சி அணி (இயல்பு நவிற்சி அணி)",
            [("Uyarvu Navirchi Ani", "உயர்வு நவிற்சி அணி"), ("Tharkurippetra Ani", "தற்குறிப்பேற்ற அணி"), ("Uruvaga Ani", "உருவக அணி")],
            "Thanmai Navirchi / Iyalbu Navirchi Ani describes a thing faithfully as it is; Uyarvu Navirchi Ani uses hyperbole/exaggeration.",
            "ஒரு பொருளின் இயல்பை உள்ளது உள்ளபடியே அழகுபடக் கூறுவது தன்மை நவிற்சி அணி (இயல்பு நவிற்சி அணி)."
        ),
        (
            c10_9, t10_9,
            "In 'அவிழ்ந்தன தோன்றி அலர்ந்தன காயா / நெகிழ்ந்தன நேர்முகை முல்லை', where different synonyms for 'bloomed' repeat, which Ani is used?",
            "ஒரே பொருளைத் தரும் பல சொற்கள் (அவிழ்ந்தன, அலர்ந்தன, நெகிழ்ந்தன) ஒரு பாடலில் வருவது எவ்வகை அணி?",
            "Porul Pinvarunilai Ani", "பொருள் பின்வருநிலையணி",
            [("Sol Pinvarunilai Ani", "சொல் பின்வருநிலையணி"), ("Sollporul Pinvarunilai Ani", "சொற்பொருள் பின்வருநிலையணி"), ("Niralnirai Ani", "நிரல்நிறை அணி")],
            "Different words carrying the SAME meaning ('blossomed') repeat in the poem — Porul Pinvarunilai Ani.",
            "செய்யுளில் வெவ்வேறு சொற்கள் வந்து ஒரே பொருளைத் (மலர்ந்தன) தருவது பொருள் பின்வருநிலையணி."
        ),
        (
            c8_8, t8_8,
            "How many types of Thalai (Metrical linking between consecutive feet) exist in Tamil prosody?",
            "நின்ற சீரின் ஈற்றசையும் வரும் சீரின் முதலசையும் ஒன்றும் 'தளை' எத்தனை வகைப்படும்?",
            "7 types", "7 வகைப்படும்",
            [("4 types", "4 வகைப்படும்"), ("6 types", "6 வகைப்படும்"), ("8 types", "8 வகைப்படும்")],
            "The 7 Thalais are Nerondraasiriya, Niraiyondraasiriya, Iyarseer Vendalai, Venseer Vendalai, Kalithalai, Ondriya Vanjithalai, and Ondraa Vanjithalai.",
            "நேரொன்றாசிரியத்தளை, நிரையொன்றாசிரியத்தளை, இயற்சீர் வெண்டளை, வெண்சீர் வெண்டளை, கலித்தளை, ஒன்றிய வஞ்சித்தளை, ஒன்றா வஞ்சித்தளை எனத் தளை 7 வகைப்படும்."
        ),
        (
            c10_8, t10_8,
            "Which Thalai (metrical links) are strictly permitted in a Venpaa?",
            "வெண்பாவிற்கு உரிய தளைகள் எவை?",
            "Iyarseer Vendalai and Venseer Vendalai only", "இயற்சீர் வெண்டளை மற்றும் வெண்சீர் வெண்டளை மட்டுமே",
            [("Aasiriya Thalai only", "ஆசிரியத்தளை மட்டும்"), ("Kalithalai and Vanjithalai", "கலித்தளை மற்றும் வஞ்சித்தளை"), ("All 7 Thalais", "ஏழு தளைகளும்")],
            "Venpaa strictly allows only Iyarseer Vendalai (மா முன் நிரை, விளம் முன் நேர்) and Venseer Vendalai (காய் முன் நேர்).",
            "வெண்பாவில் இயற்சீர் வெண்டளையும் வெண்சீர் வெண்டளையும் மட்டுமே வரும்; பிற தளைகள் வாரா."
        ),
        (
            c10_6, t10_6,
            "What is the traditional water source (Neer) and dwelling/settlement (Oor) of Marutham Thinai?",
            "மருதத் திணைக்குரிய நீர் மற்றும் ஊர் ஆகிய கருப்பொருள்கள் எவை?",
            "Manaikkinaru/Poigai (Well/Pond) and Peroor/Moodhoor", "மனைக்கிணறு, பொய்கை (நீர்) மற்றும் பேரூர், மூதூர் (ஊர்)",
            [("Aruvi/Sunai and Sirukudi", "அருவி/சுனை மற்றும் சிறுகுடி"), ("Kaattaaru and Paadi/Cheri", "காட்டாறு மற்றும் பாடி/சேரி"), ("Uvarneer and Pattinam/Paakkam", "உவர்நீர் மற்றும் பட்டினம்/பாக்கம்")],
            "Kurinji-சிறுகுடி, Mullai-பாடி/சேரி, Marutham-பேரூர்/மூதூர், Neithal-பட்டினம்/பாக்கம், Paalai-குறும்பு.",
            "மருதத் திணையின் நீர்: மனைக்கிணறு, பொய்கை; ஊர்: பேரூர், மூதூர்."
        ),
        (
            c10_6, t10_6,
            "What is the traditional settlement (Oor) and occupation (Thozhil) of Neithal Thinai?",
            "நெய்தல் திணைக்குரிய ஊர் மற்றும் தொழில் எவை?",
            "Pattinam, Paakkam; Fishing and Salt-making", "பட்டினம், பாக்கம்; மீன் பிடித்தல், உப்பு விளைவித்தல்",
            [("Sirukudi; Honey gathering and Millet farming", "சிறுகுடி; தேனெடுத்தல், தினை காத்தல்"), ("Paadi; Cattle herding", "பாடி; ஆநிரை மேய்த்தல்"), ("Peroor; Paddy cultivation", "பேரூர்; நெல்லரிதல், களை பறித்தல்")],
            "Coastal settlements were called Pattinam and Paakkam (e.g., காவிரிப்பூம்பட்டினம்), and people engaged in fishing and salt harvesting.",
            "நெய்தல் திணையின் ஊர்: பட்டினம், பாக்கம்; தொழில்: மீன் பிடித்தல், உப்பு விளைவித்தல்."
        ),
        (
            c10_6, t10_6,
            "What are the people (Makkal) of Kurinji, Mullai, Marutham, Neithal, and Paalai called respectively?",
            "ஐந்திணைகளுக்குரிய மக்களின் பெயர்கள் (குறிஞ்சி, முல்லை, மருதம், நெய்தல், பாலை) முறையே எவை?",
            "Verpan/Kuravar, Thondral/Aayar, Ooran/Uzhavar, Serppan/Parathavar, Eyinar/Maravar", "வெற்பன்/குறவர், தோன்றல்/ஆயர், ஊரன்/உழவர், சேர்ப்பன்/பரதவர், எயினர்/மறவர்",
            [("Uzhavar, Kuravar, Aayar, Maravar, Parathavar", "உழவர், குறவர், ஆயர், மறவர், பரதவர்"), ("Parathavar, Aayar, Kuravar, Uzhavar, Eyinar", "பரதவர், ஆயர், குறவர், உழவர், எயினர்"), ("Maravar, Uzhavar, Kuravar, Aayar, Parathavar", "மறவர், உழவர், குறவர், ஆயர், பரதவர்")],
            "குறிஞ்சி-குறவர்/குறத்தியர், முல்லை-ஆயர்/ஆய்ச்சியர், மருதம்-உழவர்/உழத்தியர், நெய்தல்-பரதவர்/நுளத்தியர், பாலை-எயினர்/எயிற்றியர்.",
            "குறிஞ்சி-குறவர், முல்லை-ஆயர்/இடையர், மருதம்-உழவர், நெய்தல்-பரதவர், பாலை-எயினர்/மறவர்."
        ),
        (
            c10_8, t10_8,
            "In Tamil prosody, what is 'Andhaadhi Thodai' (அந்தாதித் தொடை)?",
            "யாப்பிலக்கணத்தில் 'அந்தாதித் தொடை' என்றால் என்ன?",
            "The ending letter, syllable, or word of one line/stanza becomes the beginning of the next", "முன் அடியின் அல்லது பாடலின் இறுதி எழுத்து, அசை, சீர் அடுத்த அடியின் அல்லது பாடலின் முதலாக வருவது",
            [("Repeating the first letter in every line", "அடிதோறும் முதல் எழுத்து ஒன்றி வருவது"), ("Using opposite words in the same line", "ஒரே அடியில் எதிர்ச்சொற்கள் வருவது"), ("Ending every line with the same syllable", "அடிதோறும் இறுதி எழுத்து ஒன்றி வருவது")],
            "அந்தம் (end) + ஆதி (beginning) = அந்தாதி (e.g., அபிராமி அந்தாதி, திருவாசக நீத்தல் விண்ணப்பம்).",
            "அந்தம் (முடிவு) + ஆதி (தொடக்கம்) = அந்தாதி; ஒரு பாடலின் இறுதி அடுத்த பாடலின் முதலாகத் தொடுக்கப்படுவது."
        ),
        (
            c10_8, t10_8,
            "Which type of Aasiriyappaa has its penultimate line (ஈற்றயலடி) with 3 feet (Sindhadai) and all other lines with 4 feet?",
            "ஈற்றயலடி (கடைசிக்கு முந்தைய அடி) முச்சீராகவும் பிற அடிகள் நாற்சீராகவும் வரும் ஆசிரியப்பா எது?",
            "Nerisai Aasiriyappaa", "நேரிசை ஆசிரியப்பா",
            [("Inaikural Aasiriyappaa", "இணைக்குறள் ஆசிரியப்பா"), ("NilaiMandila Aasiriyappaa", "நிலைமண்டில ஆசிரியப்பா"), ("Adimarimandila Aasiriyappaa", "அடிமறிமண்டில ஆசிரியப்பா")],
            "Nerisai Aasiriyappaa has 3 feet in the penultimate line; NilaiMandila has 4 feet in all lines; Adimarimandila allows lines to be rearranged in any order.",
            "ஈற்றயலடி முச்சீராகவும் ஏனைய அடிகள் நாற்சீராகவும் வருவது நேரிசை ஆசிரியப்பா."
        ),
        (
            c10_8, t10_8,
            "Which poem type in Tamil grammar is written in Venpaa metre with 4 lines and a Thani-sol (தனிச்சொல்) at the end of the 2nd line?",
            "நான்கு அடிகளைக் கொண்டு இரண்டாம் அடியின் இறுதியில் தனிச்சொல் பெற்று வரும் வெண்பா எது?",
            "Nerisai Venpaa", "நேரிசை வெண்பா",
            [("Innisai Venpaa", "இன்னிசை வெண்பா"), ("Kural Venpaa", "குறள் வெண்பா"), ("Pahrodai Venpaa", "பஃறொடை வெண்பா")],
            "Nerisai Venpaa has 4 lines with a Thani-sol (தனிச்சொல்) at the end of line 2; Innisai Venpaa has 4 lines without a Thani-sol.",
            "நான்கடி பெற்று இரண்டாம் அடியின் இறுதியில் தனிச்சொல் பெற்று வருவது நேரிசை வெண்பா; தனிச்சொல் இன்றி வருவது இன்னிசை வெண்பா."
        ),
        (
            c10_9, t10_9,
            "Which classic Tamil grammar treatise specifically codifies Ani Ilakkanam (Figures of Speech)?",
            "அணி இலக்கணத்தை மட்டும் சிறப்பாகக் கூறும் தமிழ் இலக்கண நூல் எது?",
            "Dandiyalangaaram (by Dandi)", "தண்டியலங்காரம்",
            [("Yaapparungala Kaarigai", "யாப்பருங்கலக் காரிகை"), ("Nannool", "நன்னூல்"), ("Purapporul Venba Maalai", "புறப்பொருள் வெண்பாமாலை")],
            "Dandiyalangaaram (12th century) is the authoritative treatise on Ani Ilakkanam; Yaapparungala Kaarigai is for Yaappu; Nannool is for Ezhuththu & Sol.",
            "அணி இலக்கணத்தைக் கூறும் சிறந்த நூல் தண்டியலங்காரம் (ஆசிரியர்: தண்டி); யாப்புக்கு யாப்பருங்கலக் காரிகை."
        ),
        (
            c8_8, t8_8,
            "In Tamil prosody, when a word's letters are counted to form a 4-line stanza, what is the grammatical term for 'metrical scanning'?",
            "செய்யுளின் சீர்களை அசை பிரித்து வாய்பாடு காணும் முறை எவ்வாறு அழைக்கப்படுகிறது?",
            "Alagiduthal (அலகிடுதல்)", "அலகிடுதல்",
            [("Porulkol", "பொருள்கோள்"), ("Punarchi", "புணர்ச்சி"), ("Uraiyiduthal", "உரையிடுதல்")],
            "Alagiduthal (அலகிடுதல்) is the process of dividing poetic feet into Nerasai/Niraisai and assigning Vaaypaadu.",
            "செய்யுள் சீர்களை நேர், நிரை என அசை பிரித்து வாய்பாடு காண்பது அலகிடுதல் எனப்படும்."
        ),
    ]
    return _build_section(rows)


# ============================================================================
# SECTION 4: CLASSICAL, BHAKTI & SITRILAKKIYAM (இலக்கியம்) - 55 Questions
# ============================================================================
def _ilakkiyam_questions() -> list[dict]:
    c_ilak = "Sangam, Thirukkural, Kaappiyam & Modern Literature"
    t_san = "Samacheer Kalvi Class 6-10 Tamil - Ilakkiyam: சங்க இலக்கியம்"
    t_kur = "Samacheer Kalvi Class 6-10 Tamil - Ilakkiyam: திருக்குறள் & பதினெண்கீழ்க்கணக்கு"
    t_kap = "Samacheer Kalvi Class 6-10 Tamil - Ilakkiyam: காப்பியங்கள்"
    t_bha = "Samacheer Kalvi Class 6-10 Tamil - Ilakkiyam: பக்தி இலக்கியம்"
    t_sit = "Samacheer Kalvi Class 6-10 Tamil - Ilakkiyam: சிற்றிலக்கியங்கள்"

    rows = [
        (
            c_ilak, t_san,
            "Which two collections together constitute Pathinenmelkanakku (Sangam Literature)?",
            "பதினெண்மேற்கணக்கு நூல்கள் எனப்படுபவை எவை?",
            "Ettuthogai (8) and Paththuppaattu (10)", "எட்டுத்தொகையும் பத்துப்பாட்டும்",
            [("Aimperungkaappiyam and Ainjirukaappiyam", "ஐம்பெருங்காப்பியமும் ஐஞ்சிறுகாப்பியமும்"), ("Thirukkural and Naladiyar", "திருக்குறளும் நாலடியாரும்"), ("Panniru Thirumurai and Nalayira Divya Prabandham", "பன்னிரு திருமுறையும் நாலாயிர திவ்யப் பிரபந்தமும்")],
            "Pathinenmelkanakku (18 Major Works) = 8 anthologies (Ettuthogai) + 10 long idylls (Paththuppaattu).",
            "எட்டுத்தொகை (8) மற்றும் பத்துப்பாட்டு (10) ஆகிய பதினெட்டு நூல்களும் பதினெண்மேற்கணக்கு (சங்க இலக்கியம்) எனப்படும்."
        ),
        (
            c_ilak, t_san,
            "Among the Ettuthogai (Eight Anthologies), which two are Puram (heroic/external) works and which ONE is both Agam and Puram?",
            "எட்டுத்தொகை நூல்களில் புறநூல்கள் இரண்டும், அகமும் புறமும் கலந்த நூல் ஒன்றும் முறையே எவை?",
            "Puranaanooru & Pathitruppaththu (Puram); Paripaadal (Agam + Puram)", "புறநானூறு, பதிற்றுப்பத்து (புறம்); பரிபாடல் (அகப்புறம்)",
            [("Aganaanooru & Natrinai (Puram); Kalithogai (Both)", "அகநானூறு, நற்றிணை; கலித்தொகை"), ("Kurunthogai & Aingurunooru (Puram); Natrinai (Both)", "குறுந்தொகை, ஐங்குறுநூறு; நற்றிணை"), ("Puranaanooru & Kalithogai (Puram); Pathitruppaththu (Both)", "புறநானூறு, கலித்தொகை; பதிற்றுப்பத்து")],
            "5 Agam (நற்றிணை, குறுந்தொகை, ஐங்குறுநூறு, கலித்தொகை, அகநானூறு), 2 Puram (புறநானூறு, பதிற்றுப்பத்து), 1 Agappuram (பரிபாடல்).",
            "எட்டுத்தொகையில் அகம்-5, புறம்-2 (புறநானூறு, பதிற்றுப்பத்து), அகமும் புறமும்-1 (பரிபாடல்)."
        ),
        (
            c_ilak, t_san,
            "Which Ettuthogai anthology is praised with the epithet 'நல்ல' (Nalla) and which with 'நல்' (Nal)?",
            "எட்டுத்தொகை நூல்களில் 'நல்ல' என்ற அடைமொழி பெற்ற நூல் எது? 'நல்' என்ற அடைமொழி பெற்ற நூல் எது?",
            "Kurunthogai ('நல்ல குறுந்தொகை') and Natrinai ('நல் நற்றிணை')", "குறுந்தொகை ('நல்ல குறுந்தொகை') மற்றும் நற்றிணை ('நல் நற்றிணை')",
            [("Kalithogai and Paripaadal", "கலித்தொகை மற்றும் பரிபாடல்"), ("Aganaanooru and Puranaanooru", "அகநானூறு மற்றும் புறநானூறு"), ("Aingurunooru and Pathitruppaththu", "ஐங்குறுநூறு மற்றும் பதிற்றுப்பத்து")],
            "Traditional verse: 'நற்றிணை நல்ல குறுந்தொகை ஐங்குறுநூறு ஒத்த பதிற்றுப்பத்து ஓங்கு பரிபாடல் கற்றறிந்தார் ஏத்தும் கலியோடு அகம் புறம்'.",
            "'நல் நற்றிணை', 'நல்ல குறுந்தொகை', 'ஒத்த பதிற்றுப்பத்து', 'ஓங்கு பரிபாடல்', 'கற்றறிந்தார் ஏத்தும் கலி' என்பவை எட்டுத்தொகை அடைமொழிகள்."
        ),
        (
            c_ilak, t_san,
            "Which Ettuthogai work is exclusively about the Ten Chera Kings?",
            "சேர மன்னர்கள் பதின்மரின் வீரத்தையும் கொடையையும் மட்டும் பாடும் எட்டுத்தொகை நூல் எது?",
            "Pathitruppaththu", "பதிற்றுப்பத்து",
            [("Puranaanooru", "புறநானூறு"), ("Paripaadal", "பரிபாடல்"), ("Aingurunooru", "ஐங்குறுநூறு")],
            "Pathitruppaththu (Ten Tens) contains 100 poems praising 10 Chera monarchs (1st and 10th decades are lost).",
            "பத்துச் சேர மன்னர்களைப் பற்றிப் பத்துப் புலவர்கள் பாடிய நூறு பாடல்களைக் கொண்டது பதிற்றுப்பத்து."
        ),
        (
            c_ilak, t_san,
            "Who compiled Aganaanooru (Nedunthogai) and under which Pandya king's patronage?",
            "அகநானூற்றைத் (நெடுந்தொகை) தொகுத்தவர் மற்றும் தொகுப்பித்தவர் முறையே யார்?",
            "Uruthirasanmar (compiled) and Pandiyan Ukkirapperuvazhuthi (patron)", "உருத்திரசன்மர் (தொகுத்தவர்) மற்றும் பாண்டியன் உக்கிரப்பெருவழுதி (தொகுப்பித்தவர்)",
            [("Poothampoolanar and Pannadu Thantha Pandiyan", "பூதம்பூலனார் மற்றும் பன்னாடு தந்த பாண்டியன்"), ("Koodaloor Kizhaar and Yaanai Katchey Maantharan Cheral", "கூடலூர் கிழார் மற்றும் யானைக்கட்சேய் மாந்தரஞ்சேரல்"), ("Nallanthuvanar and Nedunchezhiyan", "நல்லந்துவனார் மற்றும் நெடுஞ்செழியன்")],
            "Uruthirasanmar compiled Aganaanooru under Pandiyan Ukkirapperuvazhuthi. Its 3 divisions are Kalitriyanaimirai (120), Manimidai Pavalam (180), and Niththilakkovai (100).",
            "அகநானூற்றைத் தொகுத்தவர் மதுரை உப்பூரிக்குடிகிழார் மகனார் உருத்திரசன்மர்; தொகுப்பித்தவர் பாண்டியன் உக்கிரப்பெருவழுதி."
        ),
        (
            c_ilak, t_san,
            "Who compiled Aingurunooru and which five poets composed its five Thinai sections?",
            "ஐங்குறுநூற்றைத் தொகுத்தவர் யார்?",
            "Koodaloor Kizhaar (Patron: Yaanai Katchey Maantharan Cheral Irumporai)", "புலத்துறை முற்றிய கூடலூர் கிழார் (தொகுப்பித்தவர்: யானைக்கட்சேய் மாந்தரஞ்சேரல் இரும்பொறை)",
            [("Poothampoolanar", "பூதம்பூலனார்"), ("Uruthirasanmar", "உருத்திரசன்மர்"), ("Nallanthuvanar", "நல்லந்துவனார்")],
            "Aingurunooru's 500 poems were authored by Orampogiyar (Marutham), Ammuvanar (Neithal), Kabilar (Kurinji), Othalantaiyar (Paalai), and Peyanar (Mullai).",
            "கூடலூர் கிழார் தொகுத்த ஐங்குறுநூற்றில் குறிஞ்சி-கபிலர், முல்லை-பேயனார், மருதம்-ஓரம்போகியார், நெய்தல்-அம்மூவனார், பாலை-ஓதலாந்தையார் பாடினர்."
        ),
        (
            c_ilak, t_san,
            "Which Ettuthogai anthology is praised as 'கற்றறிந்தார் ஏத்தும் கலி' (Praised by the learned) and compiled by Nallanthuvanar?",
            "'கற்றறிந்தார் ஏத்தும் கலி' எனப் போற்றப்படும் நூல் எது? இதனைத் தொகுத்தவர் யார்?",
            "Kalithogai; compiled by Nallanthuvanar", "கலித்தொகை; தொகுத்தவர் நல்லந்துவனார்",
            [("Paripaadal; compiled by Keeranthaiyar", "பரிபாடல்; கீரந்தையார்"), ("Kurunthogai; compiled by Poorikko", "குறுந்தொகை; பூரிக்கோ"), ("Natrinai; compiled by Pannadu Thantha Pandiyan", "நற்றிணை; பன்னாடு தந்த பாண்டியன்")],
            "Kalithogai (150 poems in Kalippaa metre) was compiled by Nallanthuvanar, who also authored its Neithalkali section.",
            "கலிப்பாவால் ஆன கலித்தொகையைத் தொகுத்தவர் நல்லந்துவனார்; இதன் நெய்தற்கலியைப் பாடியவரும் இவரே."
        ),
        (
            c_ilak, t_san,
            "Who authored 'யாதும் ஊரே யாவரும் கேளிர்' (Puranaanooru 192)?",
            "'யாதும் ஊரே யாவரும் கேளிர்' என்ற புகழ்பெற்ற புறநானூற்றுப் பாடலைப் பாடியவர் யார்?",
            "Kaniyan Poongundranar", "கணியன் பூங்குன்றனார்",
            [("Avvaiyar", "ஔவையார்"), ("Kabilar", "கபிலர்"), ("Pisiranthaiyar", "பிசிராந்தையார்")],
            "Kaniyan Poongundranar wrote Puranaanooru 192, celebrating universal brotherhood ('Every town is our hometown, everyone is our kin').",
            "கணியன் பூங்குன்றனார் பாடிய புறநானூற்றுப் பாடல் (192) உலக ஒற்றுமையைப் பறைசாற்றுகிறது."
        ),
        (
            c_ilak, t_san,
            "Who authored Thirumurugaatruppadai and Nedunalvaadai among the Paththuppaattu?",
            "பத்துப்பாட்டில் திருமுருகாற்றுப்படை மற்றும் நெடுநல்வாடை ஆகிய இரு நூல்களையும் பாடிய புலவர் யார்?",
            "Nakkirar", "நக்கீரர்",
            [("Kabilar", "கபிலர்"), ("Mangudi Maruthanar", "மாங்குடி மருதனார்"), ("Nappoothanar", "நப்பூதனார்")],
            "Nakkirar authored both Thirumurugaatruppadai (also in 11th Thirumurai) and Nedunalvaadai.",
            "திருமுருகாற்றுப்படை, நெடுநல்வாடை ஆகிய இரு பத்துப்பாட்டு நூல்களின் ஆசிரியர் நக்கீரர்."
        ),
        (
            c_ilak, t_san,
            "Who authored Pattinappaalai and Perumpaanaatruppadai in Paththuppaattu?",
            "பட்டினப்பாலை மற்றும் பெரும்பாணாற்றுப்படை ஆகிய இரு நூல்களின் ஆசிரியர் யார்?",
            "Kadiyaloor Uruthirangannanar", "கடியலூர் உருத்திரங்கண்ணனார்",
            [("Mudathama Kanniyar", "முடத்தாமக் கண்ணியார்"), ("Nalloor Nathathanar", "நல்லூர் நத்தத்தனார்"), ("Perunkausikanar", "பெருங்கௌசிகனார்")],
            "Kadiyaloor Uruthirangannanar sang Pattinappaalai on Karikala Cholan and Perumpaanaatruppadai on Thondaiman Ilanthiraiyan.",
            "கடியலூர் உருத்திரங்கண்ணனார் கரிகாலன் மீது பட்டினப்பாலையையும், தொண்டைமான் இளந்திரையன் மீது பெரும்பாணாற்றுப்படையையும் பாடினார்."
        ),
        (
            c_ilak, t_san,
            "Which is the shortest and which is the longest poem in Paththuppaattu?",
            "பத்துப்பாட்டில் மிகக் குறைந்த அடிகளைக் கொண்ட நூல் மற்றும் மிக அதிக அடிகளைக் கொண்ட நூல் முறையே எவை?",
            "Mullaippaattu (103 lines) and Maduraikkaanji (782 lines)", "முல்லைப்பாட்டு (103 அடிகள்) மற்றும் மதுரைக்காஞ்சி (782 அடிகள்)",
            [("Kurinjippaattu and Pattinappaalai", "குறிஞ்சிப்பாட்டு மற்றும் பட்டினப்பாலை"), ("Nedunalvaadai and Malaipadukadaam", "நெடுநல்வாடை மற்றும் மலைபடுகடாம்"), ("Porunaraatruppadai and Thirumurugaatruppadai", "பொருநராற்றுப்படை மற்றும் திருமுருகாற்றுப்படை")],
            "Mullaippaattu (by Nappoothanar) has 103 lines (shortest); Maduraikkaanji (by Mangudi Maruthanar) has 782 lines (longest).",
            "நப்பூதனாரின் முல்லைப்பாட்டு (103 அடிகள்) மிகச் சிறியது; மாங்குடி மருதனாரின் மதுரைக்காஞ்சி (782 அடிகள்) மிகப் பெரியது."
        ),
        (
            c_ilak, t_san,
            "Which Paththuppaattu work is also called 'Kootharaatruppadai' and who is its author?",
            "'கூத்தராற்றுப்படை' என்று அழைக்கப்படும் பத்துப்பாட்டு நூல் எது? அதன் ஆசிரியர் யார்?",
            "Malaipadukadaam; by Perunkausikanar", "மலைபடுகடாம்; ஆசிரியர் பெருங்கௌசிகனார்",
            [("Sirupaanaatruppadai; by Nathathanar", "சிறுபாணாற்றுப்படை; நத்தத்தனார்"), ("Porunaraatruppadai; by Mudathama Kanniyar", "பொருநராற்றுப்படை; முடத்தாமக் கண்ணியார்"), ("Kurinjippaattu; by Kabilar", "குறிஞ்சிப்பாட்டு; கபிலர்")],
            "Malaipadukadaam (583 lines) by Perunkausikanar praises the chieftain Nannan and is also called Kootharaatruppadai.",
            "இரணியமுட்டத்துப் பெருங்குன்றூர்ப் பெருங்கௌசிகனார் நன்னன் மீது பாடிய மலைபடுகடாம் 'கூத்தராற்றுப்படை' எனப்படும்."
        ),
        (
            c_ilak, t_san,
            "Who wrote Kurinjippaattu (mentioning 99 flowers) to teach Tamil culture to the Aryan king Prahaththan?",
            "ஆரிய அரசன் பிரகத்தனுக்குத் தமிழ் அறிவுறுத்தக் கபிலர் பாடிய பத்துப்பாட்டு நூல் எது?",
            "Kurinjippaattu (261 lines)", "குறிஞ்சிப்பாட்டு (261 அடிகள்)",
            [("Mullaippaattu", "முல்லைப்பாட்டு"), ("Pattinappaalai", "பட்டினப்பாலை"), ("Nedunalvaadai", "நெடுநல்வாடை")],
            "Kabilar composed Kurinjippaattu (261 lines, listing 99 mountain flowers) to introduce Tamil poetic tradition to King Prahaththan.",
            "கபிலர் 99 வகைப் பூக்களைக் குறிப்பிட்டு ஆரிய அரசன் பிரகத்தனுக்குத் தமிழ் அறிவுறுத்தப் பாடிய நூல் குறிஞ்சிப்பாட்டு."
        ),
        (
            c_ilak, t_kur,
            "How many Athikaarams (chapters) are in each of the three sections (Muppaal) of Thirukkural: Araththuppaal, Porutpaal, Inbaththuppaal?",
            "திருக்குறளின் முப்பாலான அறத்துப்பால், பொருட்பால், இன்பத்துப்பால் ஆகியவற்றில் உள்ள அதிகாரங்கள் முறையே எத்தனை?",
            "38, 70, and 25 (Total = 133)", "38, 70, மற்றும் 25 (மொத்தம் 133)",
            [("40, 68, and 25", "40, 68, மற்றும் 25"), ("38, 65, and 30", "38, 65, மற்றும் 30"), ("35, 70, and 28", "35, 70, மற்றும் 28")],
            "Araththuppaal = 38, Porutpaal = 70, Inbaththuppaal = 25 -> Total 133 chapters x 10 kurals = 1,330 couplets.",
            "அறத்துப்பால் 38, பொருட்பால் 70, இன்பத்துப்பால் 25 என மொத்தம் 133 அதிகாரங்கள், 1330 குறட்பாக்கள் உள்ளன."
        ),
        (
            c_ilak, t_kur,
            "Among the ten medieval commentators (Uraiaasiriyargal) of Thirukkural, whose commentary is considered the most authoritative?",
            "திருக்குறளுக்கு உரை எழுதிய பதின்மருள் மிகச் சிறந்ததாகப் போற்றப்படும் உரை யாருடையது?",
            "Parimelazhagar", "பரிமேலழகர்",
            [("Manakkudavar", "மணக்குடவர்"), ("Kaalingar", "காளிங்கர்"), ("Parithiyaar", "பரிதியார்")],
            "Manakkudavar wrote the earliest commentary, while Parimelazhagar's commentary is revered as the finest.",
            "திருக்குறளுக்கு முதன்முதலில் உரை எழுதியவர் மணக்குடவர்; மிகச் சிறந்த உரையாகப் போற்றப்படுவது பரிமேலழகர் உரை."
        ),
        (
            c_ilak, t_kur,
            "Who translated Thirukkural into English in 1886?",
            "திருக்குறளை 1886-இல் ஆங்கிலத்தில் மொழிபெயர்த்தவர் யார்?",
            "G.U. Pope", "ஜி.யு. போப்",
            [("Veeramamunivar", "வீரமாமுனிவர்"), ("Robert Caldwell", "ராபர்ட் கால்டுவெல்"), ("Ziegenbalg", "சீகன்பால்கு")],
            "G.U. Pope translated Thirukkural into English (1886); Veeramamunivar translated Araththuppaal and Porutpaal into Latin.",
            "ஜி.யு. போப் திருக்குறளை ஆங்கிலத்தில் மொழிபெயர்த்தார்; வீரமாமுனிவர் இலத்தீன் மொழியில் மொழிபெயர்த்தார்."
        ),
        (
            c_ilak, t_kur,
            "Which work praises the greatness of Thirukkural through 55 verses by 53 poets?",
            "திருக்குறளின் பெருமையைப் போற்றிப் பாடப்பட்ட நூல் எது?",
            "Thiruvalluvamaalai", "திருவள்ளுவமாலை",
            [("Thirukkural Urai", "திருக்குறள் உரை"), ("Naladiyar", "நாலடியார்"), ("Thirumandhiram", "திருமந்திரம்")],
            "Thiruvalluvamaalai contains 55 verses (by 53 poets) extolling Thirukkural and Thiruvalluvar.",
            "திருக்குறளின் பெருமையை உணர்த்தும் நூல் திருவள்ளுவமாலை (53 புலவர்கள் பாடிய 55 பாடல்கள்)."
        ),
        (
            c_ilak, t_kur,
            "Which Pathinenkeezhkanakku work is known as 'Velaan Vedam' (வேளாண் வேதம்) and 'Naaladi Naanooru'?",
            "'வேளாண் வேதம்' மற்றும் 'நாலடி நானூறு' என்று அழைக்கப்படும் பதினெண்கீழ்க்கணக்கு நூல் எது?",
            "Naladiyar (by Jain ascetics / Samanamunivargal)", "நாலடியார் (சமண முனிவர்கள்)",
            [("Naanmanikkadigai", "நான்மணிக்கடிகை"), ("Pazhamozhi Naanooru", "பழமொழி நானூறு"), ("Innaa Naarpathu", "இன்னா நாற்பது")],
            "Naladiyar (400 Venpaa stanzas by Jain monks, compiled by Padumanar) is revered alongside Thirukkural ('ஆலும் வேலும் பல்லுக்குறுதி, நாலும் இரண்டும் சொல்லுக்குறுதி').",
            "சமண முனிவர்கள் பாடிய நாலடியார் (400 பாடல்கள்) 'வேளாண் வேதம்', 'நாலடி நானூறு' என அழைக்கப்படுகிறது."
        ),
        (
            c_ilak, t_kur,
            "Which three Pathinenkeezhkanakku ethical works are named after traditional herbal medicines?",
            "மருந்துப் பெயரால் அமைந்த மூன்று பதினெண்கீழ்க்கணக்கு அறநூல்கள் எவை?",
            "Thirikadugam, Sirupanjamoolam, Elaathi", "திரிகடுகம், சிறுபஞ்சமூலம், ஏலாதி",
            [("Innaa Naarpathu, Iniyavai Naarpathu, Kaar Naarpathu", "இன்னா நாற்பது, இனியவை நாற்பது, கார் நாற்பது"), ("Naladiyar, Naanmanikkadigai, Aasaarakkovai", "நாலடியார், நான்மணிக்கடிகை, ஆசாரக்கோவை"), ("Pazhamozhi, Mudhumozhikkaanji, Kalavazhi", "பழமொழி, முதுமொழிக்காஞ்சி, களவழி")],
            "Thirikadugam (by Nallathanar - 3 herbs), Sirupanjamoolam (by Kariyaasan - 5 roots), Elaathi (by Kanimethaviyar - 6 spices/herbs).",
            "திரிகடுகம் (நல்லாதனார்), சிறுபஞ்சமூலம் (காரியாசான்), ஏலாதி (கணிமேதாவியார்) ஆகிய மூன்றும் மருந்துப் பெயரால் அமைந்த அறநூல்கள்."
        ),
        (
            c_ilak, t_kur,
            "Who authored 'Pazhamozhi Naanooru' and 'Naanmanikkadigai' respectively?",
            "பழமொழி நானூறு மற்றும் நான்மணிக்கடிகை ஆகிய நூல்களின் ஆசிரியர்கள் முறையே யார்?",
            "Munrurai Araiyanar and Vilambi Naaganar", "முன்றுறை அரையனார் மற்றும் விளம்பி நாகனார்",
            [("Kapilar and Poygaiyar", "கபிலர் மற்றும் பொய்கையார்"), ("Peruvayin Mulliyar and Koodaloor Kizhaar", "பெருவாயின் முள்ளியார் மற்றும் கூடலூர் கிழார்"), ("Nallathanar and Kariyaasan", "நல்லாதனார் மற்றும் காரியாசான்")],
            "Munrurai Araiyanar wrote Pazhamozhi Naanooru; Vilambi Naaganar wrote Naanmanikkadigai.",
            "பழமொழி நானூறு - முன்றுறை அரையனார்; நான்மணிக்கடிகை - விளம்பி நாகனார்."
        ),
        (
            c_ilak, t_kur,
            "Which is the ONLY Puram (war-themed) work among the 18 Pathinenkeezhkanakku texts?",
            "பதினெண்கீழ்க்கணக்கு நூல்களில் உள்ள ஒரே புறப்பொருள் நூல் எது?",
            "Kalavazhi Naarpathu (by Poygaiyar)", "களவழி நாற்பது (பொய்கையார்)",
            [("Kaar Naarpathu", "கார் நாற்பது"), ("Innaa Naarpathu", "இன்னா நாற்பது"), ("Ainthinai Aimpathu", "ஐந்திணை ஐம்பது")],
            "Pathinenkeezhkanakku consists of 11 Aram (ethical), 6 Agam (love), and 1 Puram (Kalavazhi Naarpathu by Poygaiyar).",
            "பதினெண்கீழ்க்கணக்கில் அறநூல் 11, அகநூல் 6, புறநூல் 1 (பொய்கையார் பாடிய களவழி நாற்பது)."
        ),
        (
            c_ilak, t_kap,
            "Name the five Aimperungkaappiyangal (Five Great Epics) of Tamil literature.",
            "தமிழின் ஐம்பெருங்காப்பியங்கள் எவை?",
            "Silappathikaaram, Manimegalai, Seevaga Sinthaamani, Valaiyaapathi, Kundalakesi", "சிலப்பதிகாரம், மணிமேகலை, சீவக சிந்தாமணி, வளையாபதி, குண்டலகேசி",
            [("Soolaamani, Neelakesi, Yasodhara, Udayanakumara, Nagakumara", "சூளாமணி, நீலகேசி, யசோதர காவியம், உதயணகுமார காவியம், நாககுமார காவியம்"), ("Kambaramayanam, Periyapuranam, Silappathikaaram, Manimegalai, Thirukkural", "கம்பராமாயணம், பெரியபுராணம், சிலப்பதிகாரம், மணிமேகலை, திருக்குறள்"), ("Silappathikaaram, Seevaga Sinthaamani, Soolaamani, Valaiyaapathi, Neelakesi", "சிலப்பதிகாரம், சீவக சிந்தாமணி, சூளாமணி, வளையாபதி, நீலகேசி")],
            "The Five Great Epics are Silappathikaaram, Manimegalai, Seevaga Sinthaamani, Valaiyaapathi, and Kundalakesi.",
            "சிலப்பதிகாரம், மணிமேகலை, சீவக சிந்தாமணி, வளையாபதி, குண்டலகேசி ஆகிய ஐந்தும் ஐம்பெருங்காப்பியங்கள்."
        ),
        (
            c_ilak, t_kap,
            "Which two epics are known as 'Irattaik Kaappiyangal' (Twin Epics) and who authored them?",
            "'இரட்டைக் காப்பியங்கள்' எனப்படுபவை எவை? அவற்றின் ஆசிரியர்கள் யார்?",
            "Silappathikaaram (Ilango Adigal) and Manimegalai (Seethalai Saaththanar)", "சிலப்பதிகாரம் (இளங்கோவடிகள்) மற்றும் மணிமேகலை (சீத்தலைச் சாத்தனார்)",
            [("Seevaga Sinthaamani (Thiruthakkadevar) and Soolaamani (Tholamozhithevar)", "சீவக சிந்தாமணி மற்றும் சூளாமணி"), ("Valaiyaapathi and Kundalakesi", "வளையாபதி மற்றும் குண்டலகேசி"), ("Kambaramayanam and Periyapuranam", "கம்பராமாயணம் மற்றும் பெரியபுராணம்")],
            "Silappathikaaram (by Ilango Adigal) and its sequel Manimegalai (by Coolavaanikan Seethalai Saaththanar) are the Twin Epics.",
            "இளங்கோவடிகளின் சிலப்பதிகாரமும் சீத்தலைச் சாத்தனாரின் மணிமேகலையும் தொடர்ச்சியான கதை அமைப்பால் இரட்டைக் காப்பியங்கள் எனப்படுகின்றன."
        ),
        (
            c_ilak, t_kap,
            "How many Kaandams (books) and Kaathais (cantos) does Silappathikaaram contain?",
            "சிலப்பதிகாரம் எத்தனை காண்டங்களையும் எத்தனை காதைகளையும் கொண்டது?",
            "3 Kaandams (Pugaar, Madurai, Vanji) and 30 Kaathais", "3 காண்டங்கள் (புகார், மதுரை, வஞ்சி) மற்றும் 30 காதைகள்",
            [("6 Kaandams and 30 Kaathais", "6 காண்டங்கள் மற்றும் 30 காதைகள்"), ("3 Kaandams and 25 Kaathais", "3 காண்டங்கள் மற்றும் 25 காதைகள்"), ("5 Kaandams and 30 Kaathais", "5 காண்டங்கள் மற்றும் 30 காதைகள்")],
            "Silappathikaaram has 3 Kaandams (Pugaarkkaandam 10, Maduraikkaandam 13, Vanjikkaandam 7 = 30 Kaathais) and is called 'Muththamizh Kaappiyam' and 'Kudimakkal Kaappiyam'.",
            "புகார்க்காண்டம் (10), மதுரைக்காண்டம் (13), வஞ்சிக்காண்டம் (7) என 3 காண்டங்கள், 30 காதைகள் உள்ளன."
        ),
        (
            c_ilak, t_kap,
            "Which epic is known as 'Manimegalai Thuravu' and promotes Buddhist philosophy and hunger eradication (பசிப்பிணி போக்குதல்)?",
            "'மணிமேகலைத் துறவு' என அழைக்கப்படும் பௌத்த சமயக் காப்பியம் எது?",
            "Manimegalai (30 Kaathais)", "மணிமேகலை (30 காதைகள்)",
            [("Kundalakesi", "குண்டலகேசி"), ("Silappathikaaram", "சிலப்பதிகாரம்"), ("Seevaga Sinthaamani", "சீவக சிந்தாமணி")],
            "Manimegalai by Seethalai Saaththanar is a Buddhist epic highlighting 'உண்டி கொடுத்தோர் உயிர் கொடுத்தோரே' through the magic bowl Amudhasurabhi.",
            "சீத்தலைச் சாத்தனார் இயற்றிய மணிமேகலை (30 காதைகள்) பௌத்தக் காப்பியம்; அமுதசுரபி மூலம் பசிப்பிணி போக்குவதைப் பேசுகிறது."
        ),
        (
            c_ilak, t_kap,
            "Who authored Seevaga Sinthaamani (also called 'Mananool' — Book of Marriages) and what poetic metre did he pioneer?",
            "'மணநூல்' என அழைக்கப்படும் சீவக சிந்தாமணியின் ஆசிரியர் யார்? இதில் அவர் முதன்முதலில் கையாண்ட பாவினம் எது?",
            "Thiruthakkadevar; Viruththappaa", "திருத்தக்கதேவர்; விருத்தப்பா",
            [("Naathakuththanaar; Venpaa", "நாதகுத்தனார்; வெண்பா"), ("Tholamozhithevar; Aasiriyappaa", "தோலாமொழித்தேவர்; ஆசிரியப்பா"), ("Ilango Adigal; Kalippaa", "இளங்கோவடிகள்; கலிப்பா")],
            "Thiruthakkadevar, a Jain ascetic, composed Seevaga Sinthaamani in 13 Ilambakams using Viruththappaa, inspiring Kambar.",
            "சமண முனிவர் திருத்தக்கதேவர் விருத்தப்பாவால் இயற்றிய சீவக சிந்தாமணி 13 இலம்பகங்களைக் கொண்டது."
        ),
        (
            c_ilak, t_kap,
            "Who authored Kundalakesi (Buddhist epic) and which Ainjirukaappiyam was written as its Jain refutation?",
            "பௌத்தக் காப்பியமான குண்டலகேசியின் ஆசிரியர் யார்? அதற்கு மறுப்பாக எழுந்த ஐஞ்சிறுகாப்பியம் எது?",
            "Naathakuththanaar; Neelakesi", "நாதகுத்தனார்; நீலகேசி",
            [("Tholamozhithevar; Soolaamani", "தோலாமொழித்தேவர்; சூளாமணி"), ("Thiruthakkadevar; Valaiyaapathi", "திருத்தக்கதேவர்; வளையாபதி"), ("Seethalai Saaththanar; Yasodhara Kaaviyam", "சீத்தலைச் சாத்தனார்; யசோதர காவியம்")],
            "Naathakuththanaar authored Kundalakesi (Buddhist); Neelakesi (Jain) was composed to refute Kundalakesi.",
            "நாதகுத்தனார் இயற்றிய குண்டலகேசிக்கு மறுப்பாக எழுந்த சமணக் காப்பியம் நீலகேசி."
        ),
        (
            c_ilak, t_kap,
            "Which five texts constitute Ainjirukaappiyangal (Five Minor Epics)?",
            "ஐஞ்சிறுகாப்பியங்கள் ஐந்தும் எவை?",
            "Soolaamani, Neelakesi, Yasodhara Kaaviyam, Udayanakumara Kaaviyam, Nagakumara Kaaviyam", "சூளாமணி, நீலகேசி, யசோதர காவியம், உதயணகுமார காவியம், நாககுமார காவியம்",
            [("Silappathikaaram, Manimegalai, Valaiyaapathi, Kundalakesi, Soolaamani", "சிலப்பதிகாரம், மணிமேகலை, வளையாபதி, குண்டலகேசி, சூளாமணி"), ("Kambaramayanam, Periyapuranam, Villibharatham, Naitatham, Kandhapuranam", "கம்பராமாயணம், பெரியபுராணம், வில்லிபாரதம், நைடதம், கந்தபுராணம்"), ("Soolaamani, Seevaga Sinthaamani, Valaiyaapathi, Neelakesi, Kundalakesi", "சூளாமணி, சீவக சிந்தாமணி, வளையாபதி, நீலகேசி, குண்டலகேசி")],
            "All five Ainjirukaappiyangal belong to the Jain literary tradition; Soolaamani was authored by Tholamozhithevar.",
            "சூளாமணி (தோலாமொழித்தேவர்), நீலகேசி, யசோதர காவியம், உதயணகுமார காவியம், நாககுமார காவியம் ஆகிய ஐந்தும் சமண சமயத்தைச் சேர்ந்த ஐஞ்சிறுகாப்பியங்கள்."
        ),
        (
            c_ilak, t_kap,
            "What name did Kambar himself give to his epic (Kambaramayanam), and how many Kaandams did he compose?",
            "கம்பர் தம் நூலுக்கு இட்ட பெயர் என்ன? அவர் இயற்றிய காண்டங்கள் எத்தனை?",
            "Raamavathaaram; 6 Kaandams", "இராமாவதாரம்; 6 காண்டங்கள்",
            [("Kambaramayanam; 7 Kaandams", "கம்பராமாயணம்; 7 காண்டங்கள்"), ("Raama Kaathai; 5 Kaandams", "இராம காதை; 5 காண்டங்கள்"), ("Raama Charitham; 6 Kaandams", "இராம சரிதம்; 6 காண்டங்கள்")],
            "Kambar named his work Raamavathaaram with 6 Kaandams: Baala, Ayothiyaa, Aaraniya, Kishkindhaa, Sundhara, and Yuththa Kaandam. (Uththara Kaandam was written by Ottakkoothar).",
            "கம்பர் தம் நூலுக்கு 'இராமாவதாரம்' எனப் பெயரிட்டார்; பால, அயோத்தியா, ஆரணிய, கிட்கிந்தா, சுந்தர, யுத்த காண்டம் என 6 காண்டங்களை இயற்றினார்."
        ),
        (
            c_ilak, t_kap,
            "Who was Kambar's patron (ஆதரித்த வள்ளல்) whom Kambar praised once in every 1,000 verses?",
            "கம்பரை ஆதரித்த வள்ளல் யார்?",
            "Thiruvennainalloor Sadaiyappa Vallal", "திருவெண்ணெய்நல்லூர் சடையப்ப வள்ளல்",
            [("Seethakkaathi", "சீதக்காதி"), ("Pari Vallal", "பாரி வள்ளல்"), ("Anabaaya Cholan", "அநபாயச் சோழன்")],
            "Sadaiyappa Vallal of Thiruvennainalloor patronized Kambar (born in Therazhundhoor). Kambar is praised as 'கல்வியில் பெரியர் கம்பர்', 'கம்பன் வீட்டுக் கட்டுத்தறியும் கவிபாடும்'.",
            "தேரழுந்தூரில் பிறந்த கம்பரை ஆதரித்தவர் திருவெண்ணெய்நல்லூர் சடையப்ப வள்ளல்."
        ),
        (
            c_ilak, t_kap,
            "Who authored Periyapuranam (Thiruthondar Puranam), and which Thirumurai does it constitute?",
            "பெரியபுராணம் (திருத்தொண்டர் புராணம்) இயற்றியவர் யார்? இது எத்தனையாவது திருமுறை?",
            "Sekkizhaar; 12th Thirumurai", "சேக்கிழார்; பன்னிரண்டாம் திருமுறை",
            [("Sundharar; 7th Thirumurai", "சுந்தரர்; ஏழாம் திருமுறை"), ("Nambiyandar Nambi; 11th Thirumurai", "நம்பியாண்டார் நம்பி; பதினொன்றாம் திருமுறை"), ("Kachiyappa Sivachariyar; 10th Thirumurai", "கச்சியப்ப சிவாச்சாரியார்; பத்தாம் திருமுறை")],
            "Sekkizhaar (Arulmozhi Thevar, minister to Kulothunga Chola II) composed Periyapuranam on the 63 Nayanmars; it is the 12th Thirumurai.",
            "குன்றத்தூர் சேக்கிழார் (அருண்மொழித்தேவர்) 63 நாயன்மார்களின் வரலாற்றைப் பாடிய பெரியபுராணம் 12-ஆம் திருமுறையாகும். மகாவித்துவான் மீனாட்சிசுந்தரனார் இவரை 'பக்திச் சுவை நனி சொட்டச் சொட்டப் பாடிய கவிவலவ' எனப் பாராட்டினார்."
        ),
        (
            c_ilak, t_bha,
            "Who are the three Shaiva saints (Moovar) whose hymns form 'Thevaaram' (Thirumurai 1 to 7)?",
            "தேவாரம் (முதல் ஏழு திருமுறைகள்) பாடிய மூவர் யாவர்?",
            "Thirugnanasambandhar (1-3), Thirunavukkarasar/Appar (4-6), Sundharar (7)", "திருஞானசம்பந்தர் (1-3), திருநாவுக்கரசர் (4-6), சுந்தரர் (7)",
            [("Manikkavasagar, Thirumoolar, Sekkizhaar", "மாணிக்கவாசகர், திருமூலர், சேக்கிழார்"), ("Appar, Manikkavasagar, Karaikkal Ammaiyar", "அப்பர், மாணிக்கவாசகர், காரைக்கால் அம்மையார்"), ("Sambandhar, Sundharar, Manikkavasagar", "சம்பந்தர், சுந்தரர், மாணிக்கவாசகர்")],
            "Thevaaram comprises Thirumurai 1–3 (Sambandhar), 4–6 (Appar/Thirunavukkarasar), and 7 (Sundharar). Together with Manikkavasagar (8th), they are the 'Samaya Kuravar Naalvar'.",
            "திருஞானசம்பந்தர் (1-3), திருநாவுக்கரசர் (4-6), சுந்தரர் (7) ஆகிய மூவர் பாடியது தேவாரம்."
        ),
        (
            c_ilak, t_bha,
            "Who authored Thiruvaasagam and Thirukkovaiyaar (8th Thirumurai), praised as 'திருவாசகத்திற்கு உருகார் ஒரு வாசகத்திற்கும் உருகார்'?",
            "எட்டாம் திருமுறையான திருவாசகம் மற்றும் திருக்கோவையாரை இயற்றியவர் யார்?",
            "Manikkavasagar", "மாணிக்கவாசகர்",
            [("Thirumoolar", "திருமூலர்"), ("Thirunavukkarasar", "திருநாவுக்கரசர்"), ("Sundharar", "சுந்தரர்")],
            "Manikkavasagar (born in Thiruvadhavoor) authored Thiruvaasagam (658 verses), later translated into English by G.U. Pope.",
            "திருவாதவூரில் பிறந்த மாணிக்கவாசகர் இயற்றிய திருவாசகத்தை ஜி.யு. போப் ஆங்கிலத்தில் மொழிபெயர்த்தார்."
        ),
        (
            c_ilak, t_bha,
            "Who authored Thirumandhiram (10th Thirumurai), known as 'Tamil Moovaayiram' (3,000 verses) containing 'ஒன்றே குலம் ஒருவனே தேவன்'?",
            "'தமிழ் மூவாயிரம்' எனப்படும் பத்தாம் திருமுறையான திருமந்திரத்தை இயற்றியவர் யார்?",
            "Thirumoolar", "திருமூலர்",
            [("Thirugnanasambandhar", "திருஞானசம்பந்தர்"), ("Nambiyandar Nambi", "நம்பியாண்டார் நம்பி"), ("Pattinathaar", "பட்டினத்தார்")],
            "Thirumoolar composed Thirumandhiram (3,000 verses in 9 Thandhirams), containing iconic lines like 'அன்பே சிவம்' and 'உடம்பார் அழியின் உயிரார் அழிவர்'.",
            "திருமூலர் இயற்றிய திருமந்திரம் (3000 பாடல்கள், 10-ஆம் திருமுறை) 'அன்பே சிவம்', 'ஒன்றே குலம் ஒருவனே தேவன்' போன்ற உயரிய கருத்துகளைக் கொண்டுள்ளது."
        ),
        (
            c_ilak, t_bha,
            "Who compiled the Panniru Thirumurai (Twelve Shaiva Canonical Books) under Rajaraja Chola I?",
            "பன்னிரு திருமுறைகளைத் தொகுத்தவர் யார்?",
            "Nambiyandar Nambi", "நம்பியாண்டார் நம்பி",
            [("Naathamunigal", "நாதமுனிகள்"), ("Sekkizhaar", "சேக்கிழார்"), ("Umapathi Sivam", "உமாபதி சிவம்")],
            "Nambiyandar Nambi compiled the first 11 Thirumurais (Periyapuranam was added as the 12th later).",
            "இராசராச சோழன் காலத்தில் திருமுறைகளைத் தொகுத்தவர் நம்பியாண்டார் நம்பி."
        ),
        (
            c_ilak, t_bha,
            "Who compiled the Naalaayira Divya Prabandham (4,000 Vaishnava hymns by the 12 Azhwars)?",
            "பன்னிரு ஆழ்வார்கள் பாடிய நாலாயிர திவ்யப் பிரபந்தத்தைத் தொகுத்தவர் யார்?",
            "Naathamunigal", "நாதமுனிகள்",
            [("Nambiyandar Nambi", "நம்பியாண்டார் நம்பி"), ("Ramanujar", "இராமானுஜர்"), ("Periyazhwar", "பெரியாழ்வார்")],
            "Naathamunigal compiled the 4,000 hymns of the 12 Azhwars into Naalaayira Divya Prabandham.",
            "பன்னிரு ஆழ்வார்களின் பாடல்களை நாலாயிர திவ்யப் பிரபந்தமாகத் தொகுத்தவர் நாதமுனிகள்."
        ),
        (
            c_ilak, t_bha,
            "Who is the ONLY woman among the 12 Azhwars, and what are her two works?",
            "பன்னிரு ஆழ்வார்களுள் ஒரே பெண் ஆழ்வார் யார்? அவர் இயற்றிய இரு நூல்கள் எவை?",
            "Aandaal (Kodhai); Thiruppaavai and Naachiyaar Thirumozhi", "ஆண்டாள்; திருப்பாவை மற்றும் நாச்சியார் திருமொழி",
            [("Karaikkal Ammaiyar; Arputha Thiruvandhaadhi", "காரைக்கால் அம்மையார்; அற்புதத் திருவந்தாதி"), ("Avvaiyar; Vinayagar Agaval", "ஔவையார்; விநாயகர் அகவல்"), ("Mangaiyarkkarasi; Thiruppallandu", "மங்கையர்க்கரசி; திருப்பல்லாண்டு")],
            "Aandaal (foster daughter of Periyazhwar, called 'சூடிக் கொடுத்த சுடர்க்கொடி') composed Thiruppaavai (30 verses) and Naachiyaar Thirumozhi (143 verses).",
            "பெரியாழ்வாரின் வளர்ப்பு மகளான ஆண்டாள் (சூடிக் கொடுத்த சுடர்க்கொடி) திருப்பாவை மற்றும் நாச்சியார் திருமொழியை இயற்றினார்."
        ),
        (
            c_ilak, t_bha,
            "Who authored 'Thiruvaimozhi' (part of Naalaayira Divya Prabandham) and is revered as 'Maran' and 'Sadagopan'?",
            "'திருவாய்மொழி' இயற்றிய ஆழ்வார் யார்?",
            "Nammazhwar", "நம்மாழ்வார்",
            [("Thirumangai Azhwar", "திருமங்கை ஆழ்வார்"), ("Kulasekara Azhwar", "குலசேகர ஆழ்வார்"), ("Poygai Azhwar", "பொய்கையாழ்வார்")],
            "Nammazhwar authored Thiruvaimozhi (1,102 verses), Thiruviruththam, Thiruvaasiriyam, and Periya Thiruvandhaadhi.",
            "நம்மாழ்வார் (மாறன், சடகோபன்) திருவாய்மொழி உள்ளிட்ட நான்கு பிரபந்தங்களை அருளினார்."
        ),
        (
            c_ilak, t_bha,
            "Who authored 'Perumaal Thirumozhi' (sung by a Chera king turned devotee, featured in Samacheer Class 10)?",
            "'பெருமாள் திருமொழி' இயற்றிய ஆழ்வார் யார்?",
            "Kulasekara Azhwar", "குலசேகராழ்வார்",
            [("Periyazhwar", "பெரியாழ்வார்"), ("Thondaradippodi Azhwar", "தொண்டரடிப்பொடி ஆழ்வார்"), ("Thiruppaan Azhwar", "திருப்பாணாழ்வார்")],
            "Kulasekara Azhwar (a Chera monarch) authored Perumaal Thirumozhi (105 verses) in Naalaayira Divya Prabandham.",
            "சேர மன்னரான குலசேகராழ்வார் பெருமாள் திருமொழியை (105 பாடல்கள்) இயற்றினார்."
        ),
        (
            c_ilak, t_bha,
            "Who authored 'Seerappuraanam' (Islamic epic on Prophet Muhammad) and 'Thembavani' (Christian epic on St. Joseph) respectively?",
            "சீறாப்புராணம் மற்றும் தேம்பாவணி ஆகிய காப்பியங்களின் ஆசிரியர்கள் முறையே யார்?",
            "Umaruppulavar and Veeramamunivar", "உமறுப்புலவர் மற்றும் வீரமாமுனிவர்",
            [("H.A. Krishna Pillai and Umaruppulavar", "எச்.ஏ. கிருஷ்ணப்பிள்ளை மற்றும் உமறுப்புலவர்"), ("Veeramamunivar and G.U. Pope", "வீரமாமுனிவர் மற்றும் ஜி.யு. போப்"), ("Kunangudi Masthan and Umaruppulavar", "குணங்குடி மஸ்தான் மற்றும் உமறுப்புலவர்")],
            "Umaruppulavar (patronized by Seethakkaathi and Abul Kasim) wrote Seerappuraanam; Veeramamunivar (Constanzo Beschi) wrote Thembavani; H.A. Krishna Pillai wrote Ratchanya Yaathrigam.",
            "சீறாப்புராணம் - உமறுப்புலவர்; தேம்பாவணி - வீரமாமுனிவர்; இரட்சணிய யாத்திரிகம் - எச்.ஏ. கிருஷ்ணப்பிள்ளை."
        ),
        (
            c_ilak, t_sit,
            "How many types of Sitrilakkiyangal (Minor literary genres / Prabandhams) are traditionally enumerated in Tamil?",
            "தமிழில் சிற்றிலக்கியங்கள் (பிரபந்தங்கள்) எத்தனை வகைப்படும்?",
            "96 types", "96 வகைப்படும்",
            [("64 types", "64 வகைப்படும்"), ("32 types", "32 வகைப்படும்"), ("108 types", "108 வகைப்படும்")],
            "Traditional Tamil poetics (Pattiyal) classifies Sitrilakkiyam into 96 genres (e.g., Kalambagam, Barani, Ulaa, Thoothu, Pillaithamizh, Pallu, Kuravanji).",
            "தமிழில் கலம்பகம், பரணி, உலா, தூது, பிள்ளைத்தமிழ், பள்ளு, குறவஞ்சி முதலான சிற்றிலக்கியங்கள் 96 வகைப்படும்."
        ),
        (
            c_ilak, t_sit,
            "Which is the first Kalambagam in Tamil literature, and how many elements (Uruppugal) does a Kalambagam contain?",
            "தமிழின் முதல் கலம்பக நூல் எது? கலம்பகம் எத்தனை உறுப்புகளைக் கொண்டது?",
            "Nandhikkalambagam; 18 elements", "நந்திக்கலம்பகம்; 18 உறுப்புகள்",
            [("Maduraikkalambagam; 12 elements", "மதுரைக்கலம்பகம்; 12 உறுப்புகள்"), ("Kaasikkalambagam; 10 elements", "காசிக்கலம்பகம்; 10 உறுப்புகள்"), ("Thillai Kalambagam; 16 elements", "தில்லைக் கலம்பகம்; 16 உறுப்புகள்")],
            "கலம் (12) + பகம் (6) = 18 elements. Nandhikkalambagam (on Pallava king Nandhivarman III) is the first Kalambagam.",
            "கலம் (12) + பகம் (6) = 18 உறுப்புகள். மூன்றாம் நந்திவர்மன் மீது பாடப்பட்ட நந்திக்கலம்பகம் தமிழின் முதல் கலம்பகம்."
        ),
        (
            c_ilak, t_sit,
            "Who authored 'Kalingaththupparani' (the first Barani in Tamil), and what is the qualification of a hero in Barani literature?",
            "தமிழின் முதல் பரணி நூலான 'கலிங்கத்துப்பரணி' இயற்றியவர் யார்? பரணி எத்தகைய வீரனைப் பாடும்?",
            "Jayamkondar; a hero who slew 1,000 elephants in battle", "செயங்கொண்டார்; போரில் ஆயிரம் யானைகளைக் கொன்ற வீரன்",
            [("Ottakkoothar; a hero who conquered 100 forts", "ஒட்டக்கூத்தர்; நூறு கோட்டை வென்றவன்"), ("Kumarakuruparar; a hero who ruled 3 kingdoms", "குமரகுருபரர்; மூன்று நாடு ஆண்டவன்"), ("Pugazhendhi; a hero who gave 1,000 chariots", "புகழேந்தி; ஆயிரம் தேர் கொடுத்தவன்")],
            "Jayamkondar sang Kalingaththupparani on Kulothunga Chola I's victory over Kalinga ('ஆனை ஆயிரம் அமரிடை வென்ற மானவனுக்கு வகுப்பது பரணி').",
            "செயங்கொண்டார் முதலாம் குலோத்துங்க சோழனின் கலிங்க வெற்றியைப் பாடியது கலிங்கத்துப்பரணி; இது 599 தாழிசைகளைக் கொண்டது."
        ),
        (
            c_ilak, t_sit,
            "Who authored 'Moovarulaa' (three Ulaa poems on Chola kings) and what metre is used in Ulaa literature?",
            "'மூவருலா' இயற்றியவர் யார்? உலா எவ்வகைப் பாவால் பாடப்படும்?",
            "Ottakkoothar; Kalivenpaa", "ஒட்டக்கூத்தர்; கலிவெண்பா",
            [("Jayamkondar; Aasiriyappaa", "செயங்கொண்டார்; ஆசிரியப்பா"), ("Kalamegam; Kattalai Kaliththurai", "காளமேகம்; கட்டளைக் கலித்துறை"), ("Kumarakuruparar; Viruththappaa", "குமரகுருபரர்; விருத்தப்பா")],
            "Ottakkoothar composed Vikrama Cholan Ulaa, Kulothunga Cholan Ulaa, and Rajaraja Cholan Ulaa (Moovarulaa) in Kalivenpaa metre describing 7 stages of women (பேதை முதல் பேரிளம்பெண் வரை).",
            "ஒட்டக்கூத்தர் இயற்றிய மூவருலா கலிவெண்பாவால் ஆனது; இதில் பேதை, பெதும்பை, மங்கை, மடந்தை, அரிவை, தெரிவை, பேரிளம்பெண் என எழுவகைப் பருவ மகளிரைப் பாடுவர்."
        ),
        (
            c_ilak, t_sit,
            "In Pillaithamizh (10 Paruvams, 100 verses), which last THREE Paruvams differ between Aanpaal (Boy) and Penpaal (Girl) Pillaithamizh?",
            "பிள்ளைத்தமிழின் பத்துப் பருவங்களில் ஆண்பால் மற்றும் பெண்பால் பிள்ளைத்தமிழில் வேறுபடும் இறுதி மூன்று பருவங்கள் எவை?",
            "Aanpaal: Sitril, Siruparai, Siruther; Penpaal: Kazhangu, Ammaanai, Oosal", "ஆண்பால்: சிற்றில், சிறுபறை, சிறுதேர்; பெண்பால்: கழங்கு, அம்மானை, ஊசல்",
            [("Kaappu, Sengeerai, Thaal", "காப்பு, செங்கீரை, தால்"), ("Sappani, Muththam, Varugai", "சப்பாணி, முத்தம், வருகை"), ("Ampuli, Muththam, Oosal", "அம்புலி, முத்தம், ஊசல்")],
            "First 7 Paruvams (காப்பு, செங்கீரை, தால், சப்பாணி, முத்தம், வருகை, அம்புலி) are common; last 3 differ: சிற்றில், சிறுபறை, சிறுதேர் (boys) vs கழங்கு/நீராடல், அம்மானை, ஊசல் (girls).",
            "முதல் ஏழு பருவங்கள் பொதுவானவை; இறுதி மூன்று பருவங்கள் ஆண்பாலுக்குச் சிற்றில், சிறுபறை, சிறுதேர்; பெண்பாலுக்குக் கழங்கு, அம்மானை, ஊசல்."
        ),
        (
            c_ilak, t_sit,
            "Who authored 'Muthukumaraswamy Pillaithamizh' and 'Meenatchiyammai Pillaithamizh'?",
            "முத்துக்குமாரசாமி பிள்ளைத்தமிழ் மற்றும் மீனாட்சியம்மை பிள்ளைத்தமிழ் ஆகிய நூல்களை இயற்றியவர் யார்?",
            "Kumarakuruparar", "குமரகுருபரர்",
            [("Pagazhikkoothar", "பகழிக்கூத்தர்"), ("Ottakkoothar", "ஒட்டக்கூத்தர்"), ("Thirikooda Rasappak Kavirayar", "திரிகூட ராசப்பக் கவிராயர்")],
            "Kumarakuruparar (17th century) also authored Needhineri Vilakkam, Kandar Kalivenpaa, and Sakalakalavalli Maalai.",
            "குமரகுருபரர் முத்துக்குமாரசாமி பிள்ளைத்தமிழ், மீனாட்சியம்மை பிள்ளைத்தமிழ், நீதிநெறி விளக்கம், கந்தர் கலிவெண்பா ஆகியவற்றை இயற்றினார்."
        ),
        (
            c_ilak, t_sit,
            "Which Sitrilakkiyam celebrates agricultural life (உழத்திப்பாட்டு) and what is its most famous example?",
            "'உழத்திப்பாட்டு' என்று அழைக்கப்படும் சிற்றிலக்கியம் எது? அதன் புகழ்பெற்ற நூல் எது?",
            "Pallu; Mukkoodarpallu", "பள்ளு; முக்கூடற்பள்ளு",
            [("Kuravanji; Thirukutrala Kuravanji", "குறவஞ்சி; திருக்குற்றாலக் குறவஞ்சி"), ("Thoothu; Thamizhviduthoothu", "தூது; தமிழ்விடு தூது"), ("Andhaadhi; Abirami Andhaadhi", "அந்தாதி; அபிராமி அந்தாதி")],
            "Mukkoodarpallu (by Ennayinaa Pulavar / anonymous) depicts the agrarian life, paddy varieties, and fish of the Mukkoodal region.",
            "மருத நில உழவர்களின் வாழ்வியலைப் பாடும் பள்ளு இலக்கியம் 'உழத்திப்பாட்டு' எனப்படும்; சிறந்த நூல் முக்கூடற்பள்ளு."
        ),
        (
            c_ilak, t_sit,
            "Who authored 'Thirukutrala Kuravanji' (a dramatic dance-poem set in Courtallam)?",
            "'திருக்குற்றாலக் குறவஞ்சி' என்ற புகழ்பெற்ற சிற்றிலக்கியத்தை இயற்றியவர் யார்?",
            "Thirikooda Rasappak Kavirayar", "திரிகூட ராசப்பக் கவிராயர்",
            [("Kumarakuruparar", "குமரகுருபரர்"), ("Abirami Bhattar", "அபிராமி பட்டர்"), ("Arunagirinathar", "அருணகிரிநாதர்")],
            "Thirikooda Rasappak Kavirayar composed Thirukutrala Kuravanji (featuring Vasanthavalli and Singi) in the 18th century.",
            "திரிகூட ராசப்பக் கவிராயர் குற்றாலநாதர் மீது திருக்குற்றாலக் குறவஞ்சியை இயற்றினார்."
        ),
        (
            c_ilak, t_sit,
            "In 'Thamizhviduthoothu' (268 Kannigal, Kalivenpaa metre), which deity in Madurai is Tamil sent as a messenger to?",
            "268 கண்ணிகளைக் கொண்ட 'தமிழ்விடு தூது' என்ற சிற்றிலக்கியம் மதுரையில் வீற்றிருக்கும் எந்த இறைவனிடம் தமிழைத் தூதாக அனுப்புகிறது?",
            "Madurai Sokkanathar", "மதுரை சொக்கநாதர்",
            [("Thiruchendur Murugan", "திருச்செந்தூர் முருகன்"), ("Srirangam Ranganathar", "திருவரங்கம் அரங்கநாதர்"), ("Thillai Natarajar", "தில்லை நடராசர்")],
            "Thamizhviduthoothu (author unknown, published by U.Ve.Sa. in 1930) sends Tamil as a messenger to Lord Sokkanathar of Madurai.",
            "உ.வே.சா. 1930-இல் பதிப்பித்த தமிழ்விடு தூது, மதுரை சொக்கநாதரிடம் தமிழைத் தூதாக அனுப்புவதாகப் பாடப்பட்டது."
        ),
        (
            c_ilak, t_sit,
            "Which poet is called 'Chandhappulavar' (Master of rhythm) for composing 'Thiruppugazh'?",
            "திருப்புகழ் பாடி 'சந்தக்கவிமணி' / 'சந்தப்புலவர்' எனப் போற்றப்படுபவர் யார்?",
            "Arunagirinathar", "அருணகிரிநாதர்",
            [("Kalamega Pulavar", "காளமேகப் புலவர்"), ("Pugazhendhi Pulavar", "புகழேந்திப் புலவர்"), ("Villipuththooraar", "வில்லிபுத்தூரார்")],
            "Arunagirinathar (15th century) composed Thiruppugazh, Kandar Anuboothi, and Kandar Alangaaram in intricate rhythmic metres.",
            "அருணகிரிநாதர் திருப்புகழ், கந்தர் அனுபூதி, கந்தர் அலங்காரம் ஆகியவற்றைச் சந்த நயத்துடன் பாடினார்."
        ),
        (
            c_ilak, t_sit,
            "Who authored 'Nalavenpaa' and earned the title 'வெண்பாவிற் புகழேந்தி'?",
            "'வெண்பாவிற் புகழேந்தி' எனப் போற்றப்படும் நளவெண்பா நூலின் ஆசிரியர் யார்?",
            "Pugazhendhi Pulavar", "புகழேந்திப் புலவர்",
            [("Ottakkoothar", "ஒட்டக்கூத்தர்"), ("Athiveeraramapandiyan", "அதிவீரராம பாண்டியன்"), ("Villipuththooraar", "வில்லிபுத்தூரார்")],
            "Pugazhendhi Pulavar (patronized by Chandiran Swarki) authored Nalavenpaa (424 Venpaas in 3 Kaandams).",
            "சந்திரன் சுவர்க்கியால் ஆதரிக்கப்பட்ட புகழேந்திப் புலவர் நளவெண்பாவை இயற்றினார்."
        ),
        (
            c_ilak, t_sit,
            "Who authored 'Vetriverkai' (also called Narunthogai) and 'Naidatham'?",
            "'வெற்றிவேற்கை' (நறுந்தொகை) மற்றும் 'நைடதம்' ஆகிய நூல்களை இயற்றியவர் யார்?",
            "Athiveeraramapandiyan", "அதிவீரராம பாண்டியன்",
            [("Avvaiyar", "ஔவையார்"), ("Ulakanaathar", "உலகநாதர்"), ("Sivaprakasar", "சிவப்பிரகாசர்")],
            "King Athiveeraramapandiyan of Korkai authored Vetriverkai (Narunthogai), Naidatham, and Kaasikaandam.",
            "கொற்கை அரசர் அதிவீரராம பாண்டியன் வெற்றிவேற்கை (நறுந்தொகை), நைடதம், காசிக்காண்டம் ஆகியவற்றை இயற்றினார்."
        ),
        (
            c_ilak, t_sit,
            "Which medieval poet is called 'Aasukavi' (Extempore poet) and famous for Siledai (double-meaning) poems?",
            "சிலேடைப் பாடல்கள் பாடுவதில் வல்லவரும் 'ஆசுகவி' எனப் போற்றப்படுபவருமான புலவர் யார்?",
            "Kalamega Pulavar (Varadhan)", "காளமேகப் புலவர் (வரதன்)",
            [("Pugazhendhi Pulavar", "புகழேந்திப் புலவர்"), ("Ottakkoothar", "ஒட்டக்கூத்தர்"), ("Jayamkondar", "செயங்கொண்டார்")],
            "Kalamega Pulavar (original name Varadhan) authored Thiruvanaikkaa Ulaa, Saraswathi Maalai, and numerous witty Siledai verses.",
            "வரதன் என்ற இயற்பெயர் கொண்ட காளமேகப் புலவர் சிலேடைப் பாடல்களுக்கும் 'ஆசுகவி' திறமைக்கும் புகழ்பெற்றவர்."
        ),
        (
            c_ilak, t_sit,
            "Who authored 'Aaththichoodi', 'Konraivendhan', 'Moodhurai' (Vaakkundaam), and 'Nalvazhi'?",
            "ஆத்திசூடி, கொன்றைவேந்தன், மூதுரை, நல்வழி ஆகிய அறநூல்களை இயற்றியவர் யார்?",
            "Avvaiyar (12th century)", "ஔவையார்",
            [("Karaikkal Ammaiyar", "காரைக்கால் அம்மையார்"), ("Kakkaipaadiniyar", "காக்கைப்பாடினியார்"), ("Velliveethiyar", "வெள்ளிவீதியார்")],
            "The medieval Avvaiyar authored Aaththichoodi, Konraivendhan, Moodhurai (31 verses), and Nalvazhi (40 verses).",
            "ஆத்திசூடி, கொன்றைவேந்தன், மூதுரை (வாக்குண்டாம்), நல்வழி ஆகிய நான்கு நீதிநூல்களையும் இயற்றியவர் ஔவையார்."
        ),
        (
            c_ilak, t_sit,
            "Who authored 'Thiruvarutpaa' (6 Thirumurais) and founded Samarasa Suddha Sanmarga Sangam at Vadalur?",
            "'திருவருட்பா' இயற்றி வடலூரில் சமரச சுத்த சன்மார்க்க சத்திய சங்கத்தை நிறுவியவர் யார்?",
            "Ramalinga Adigalar (Vallalar)", "இராமலிங்க அடிகளார் (வள்ளலார்)",
            [("Thayumanavar", "தாயுமானவர்"), ("Pattinathaar", "பட்டினத்தார்"), ("Meikandaar", "மெய்கண்டார்")],
            "Vallalar (Ramalinga Adigalar, 1823–1874) authored Thiruvarutpaa ('வாடிய பயிரைக் கண்டபோதெல்லாம் வாடினேன்') and established Sathya Dharmasalai (1867).",
            "வள்ளலார் எனப்படும் இராமலிங்க அடிகளார் திருவருட்பாவை இயற்றினார்; வடலூரில் சத்திய தருமசாலையை நிறுவினார்."
        ),
    ]
    return _build_section(rows)


# ============================================================================
# SECTION 5: MODERN LITERATURE & TAMIL SCHOLARS (தற்கால இலக்கியம்) - 42 Questions
# ============================================================================
def _modern_scholars_questions() -> list[dict]:
    c_mod = "Sangam, Thirukkural, Kaappiyam & Modern Literature"
    t_mod = "Samacheer Kalvi Class 6-10 Tamil - Ilakkiyam: தற்கால இலக்கியம்"
    t_sch = "Samacheer Kalvi Class 6-10 Tamil - Ilakkiyam: தமிழ் அறிஞர்கள்"

    rows = [
        (
            c_mod, t_mod,
            "Which three major poetic works of Mahakavi Subramania Bharathiyar are known as his 'Mupperum Paadalgal'?",
            "மகாகவி பாரதியாரின் 'முப்பெரும் பாடல்கள்' என அழைக்கப்படுபவை எவை?",
            "Kannan Paattu, Kuyil Paattu, Paanjaali Sabadham", "கண்ணன் பாட்டு, குயில் பாட்டு, பாஞ்சாலி சபதம்",
            [("Paappa Paattu, Puthiya Aaththichoodi, Vinayagar Naanmanimaalai", "பாப்பாப் பாட்டு, புதிய ஆத்திசூடி, விநாயகர் நான்மணிமாலை"), ("Kudumba Vilakku, Paandiyan Parisu, Azhagin Sirippu", "குடும்ப விளக்கு, பாண்டியன் பரிசு, அழகின் சிரிப்பு"), ("Malai Kallan, En Kathai, Avanum Avalum", "மலைக்கள்ளன், என் கதை, அவனும் அவளும்")],
            "Bharathiyar (1882–1921, Ettayapuram) wrote Kannan Paattu, Kuyil Paattu, and Paanjaali Sabadham; Bharathidasan praised him as 'சிந்துக்குத் தந்தை' and 'நீடுதுயில் நீக்கப் பாடிவந்த நிலா'.",
            "கண்ணன் பாட்டு, குயில் பாட்டு, பாஞ்சாலி சபதம் ஆகிய மூன்றும் பாரதியாரின் முப்பெரும் பாடல்கள் எனப்படும்."
        ),
        (
            c_mod, t_mod,
            "Which newspapers/magazines were edited by Mahakavi Bharathiyar?",
            "பாரதியார் ஆசிரியராகப் பணியாற்றிய இதழ்கள் எவை?",
            "India, Vijaya, Chakravarthini, Swadesamitran", "இந்தியா, விஜயா, சக்ரவர்த்தினி, சுதேசமித்திரன்",
            [("Kuyil, Thenmozhi, Thamizhchittu", "குயில், தென்மொழி, தமிழ்ச்சிட்டு"), ("Navasakthi, Desabakthan", "நவசக்தி, தேசபக்தன்"), ("Manikkodi, Kalaimagal", "மணிக்கொடி, கலைமகள்")],
            "Bharathiyar served as sub-editor of Swadesamitran and edited India (first Tamil newspaper to print political cartoons), Vijaya, and Chakravarthini.",
            "சுதேசமித்திரன், இந்தியா, விஜயா, சக்ரவர்த்தினி ஆகிய இதழ்களில் பாரதியார் பணியாற்றினார்; தமிழில் முதன்முதலில் கருத்துப்படங்களை (கேலிச்சித்திரம்) அறிமுகப்படுத்தியவர் இவரே."
        ),
        (
            c_mod, t_mod,
            "What was the original name of Pavendar Bharathidasan, and for which play did he win the Sahitya Akademi Award (1969)?",
            "பாவேந்தர் பாரதிதாசனின் இயற்பெயர் என்ன? அவருக்கு சாகித்திய அகாதெமி விருது பெற்றுத் தந்த நாடக நூல் எது?",
            "Kanagasubburathinam; Pisiranthaiyar", "கனகசுப்புரத்தினம்; பிசிராந்தையார்",
            [("Rajagopalan; Thaenmazhai", "இராஜகோபாலன்; தேன்மழை"), ("Ethiraasalu; Thamizhachiyin Kaththi", "எத்திராசலு; தமிழச்சியின் கத்தி"), ("Thuraiarasu; Poongodi", "துரைராசு; பூங்கொடி")],
            "Bharathidasan (1891–1964, Puducherry) was born Kanagasubburathinam; his play 'Pisiranthaiyar' won the 1969 Sahitya Akademi Award posthumously.",
            "கனகசுப்புரத்தினம் என்ற இயற்பெயர் கொண்ட பாரதிதாசனின் 'பிசிராந்தையார்' நாடகம் 1969-இல் சாகித்திய அகாதெமி விருது பெற்றது."
        ),
        (
            c_mod, t_mod,
            "Who wrote 'Kudumba Vilakku', 'Irutta Veedu', 'Paandiyan Parisu', and 'Azhagin Sirippu'?",
            "குடும்ப விளக்கு, இருண்ட வீடு, பாண்டியன் பரிசு, அழகின் சிரிப்பு ஆகிய நூல்களை இயற்றியவர் யார்?",
            "Bharathidasan", "பாரதிதாசன்",
            [("Bharathiyar", "பாரதியார்"), ("Vaanidasan", "வாணிதாசன்"), ("Suradha", "சுரதா")],
            "Bharathidasan ('புரட்சிக்கவி', 'பாவேந்தர்') authored Kudumba Vilakku, Irutta Veedu, Paandiyan Parisu, Azhagin Sirippu, and Tamil Iyakkam.",
            "புரட்சிக்கவி பாரதிதாசன் குடும்ப விளக்கு, இருண்ட வீடு, பாண்டியன் பரிசு, அழகின் சிரிப்பு ஆகியவற்றை இயற்றினார்."
        ),
        (
            c_mod, t_mod,
            "Who is known as 'Gandhiya Kavignar' and was appointed the first Poet Laureate (Arasavai Kavignar) of Tamil Nadu?",
            "'காந்தியக் கவிஞர்' என அழைக்கப்படுபவரும் தமிழகத்தின் முதல் அரசவைக் கவிஞருமானவர் யார்?",
            "Namakkal Kavignar Ve. Ramalinganar", "நாமக்கல் கவிஞர் வெ. இராமலிங்கனார்",
            [("Kavimani Desigavinayagam Pillai", "கவிமணி தேசிக விநாயகனார்"), ("Kannadasan", "கண்ணதாசன்"), ("Bharathidasan", "பாரதிதாசன்")],
            "Namakkal Kavignar Ve. Ramalinganar wrote 'கத்தியின்றி ரத்தமின்றி யுத்தமொன்று வருகுது', 'மலைக்கள்ளன்', 'என் கதை', and 'சங்கொலி'.",
            "நாமக்கல் கவிஞர் வெ. இராமலிங்கனார் தமிழகத்தின் முதல் அரசவைக் கவிஞர்; மலைக்கள்ளன், என் கதை, சங்கொலி ஆகியவற்றை எழுதியவர்."
        ),
        (
            c_mod, t_mod,
            "Who authored 'Aasiya Jothi', 'Malarum Maalaiyum', and 'Marumakkal Vazhi Maanmiyam' and is titled 'Kavimani'?",
            "'ஆசிய ஜோதி', 'மலரும் மாலையும்', 'மருமக்கள் வழி மான்மியம்' ஆகிய நூல்களை இயற்றிய 'கவிமணி' யார்?",
            "Desigavinayagam Pillai", "தேசிக விநாயகனார்",
            [("Ve. Ramalinganar", "வெ. இராமலிங்கனார்"), ("Vaanidasan", "வாணிதாசன்"), ("Mudiyarasan", "முடியரசன்")],
            "Kavimani Desigavinayagam Pillai (Theroor, Kanyakumari) adapted Edwin Arnold's 'Light of Asia' as 'Aasiya Jothi' and Omar Khayyam's Rubaiyat into Tamil.",
            "கவிமணி தேசிக விநாயகனார் ஆசிய ஜோதி, மலரும் மாலையும், குழந்தைச் செல்வம், உமர்கய்யாம் பாடல்கள் ஆகியவற்றை இயற்றினார்."
        ),
        (
            c_mod, t_mod,
            "Which poet is called 'Thamizhnaattu Wordsworth' (தமிழ்நாட்டு வேர்ட்ஸ்வொர்த்) and 'Kavignareru'?",
            "'தமிழ்நாட்டு வேர்ட்ஸ்வொர்த்' மற்றும் 'கவிஞரேறு' எனப் போற்றப்படும் கவிஞர் யார்?",
            "Vaanidasan (Ethiraasalu / Arangasami)", "வாணிதாசன் (எத்திராசலு / அரங்கசாமி)",
            [("Suradha", "சுரதா"), ("Mudiyarasan", "முடியரசன்"), ("Kannadasan", "கண்ணதாசன்")],
            "Vaanidasan (student of Bharathidasan) authored Thamizhachiyin Kaththi, Kodimullai, Thoduvan, and Ezhiloviyam; he received the French Chevalier award.",
            "பாரதிதாசனின் மாணவரான வாணிதாசன் (அரங்கசாமி என்ற எத்திராசலு) 'தமிழகத்தின் வேர்ட்ஸ்வொர்த்' என அழைக்கப்படுகிறார்."
        ),
        (
            c_mod, t_mod,
            "Who is called 'Uvamai Kavignar' (Poet of Similes) and authored 'Thaenmazhai', 'Amudhum Thaenum', and 'Thuraigam'?",
            "'உவமைக் கவிஞர்' எனப் போற்றப்படுபவரும் 'தேன்மழை' நூலின் ஆசிரியருமானவர் யார்?",
            "Suradha (Raasagopalan)", "சுரதா (இராசகோபாலன்)",
            [("Vaanidasan", "வாணிதாசன்"), ("Mudiyarasan", "முடியரசன்"), ("Meera", "மீரா")],
            "Suradha (short for Subburathina-daasan; original name Raasagopalan) won the Tamil Nadu Government award for 'Thaenmazhai' and published the all-verse magazine 'Kaaviyam'.",
            "சுப்புரத்தினதாசன் (சுரதா - இயற்பெயர் இராசகோபாலன்) 'உவமைக் கவிஞர்' எனப்படுகிறார்; இவரது 'தேன்மழை' தமிழக அரசின் பரிசு பெற்றது."
        ),
        (
            c_mod, t_mod,
            "What was Kaviarasu Kannadasan's original name, and which historical novel won him the 1980 Sahitya Akademi Award?",
            "கவியரசு கண்ணதாசனின் இயற்பெயர் என்ன? அவருக்கு 1980-இல் சாகித்திய அகாதெமி விருது பெற்றுத் தந்த புதினம் எது?",
            "Muththaiah; Cheramaan Kaadhali", "முத்தையா; சேரமான் காதலி",
            [("Thuraiarasu; Poongodi", "துரைராசு; பூங்கொடி"), ("Arangasami; Kodimullai", "அரங்கசாமி; கொடிமுல்லை"), ("Somasundaram; Kallikkaattu Ithigaasam", "சோமசுந்தரம்; கள்ளிக்காட்டு இதிகாசம்")],
            "Kannadasan (Muththaiah, Sirukoodalpatti) authored Yesu Kaaviyam, Aattanaaththi Aadhimanthi, Vanavaasam, and Cheramaan Kaadhali (1980 Sahitya Akademi Award).",
            "முத்தையா என்ற இயற்பெயர் கொண்ட கண்ணதாசனின் 'சேரமான் காதலி' புதினம் 1980-இல் சாகித்திய அகாதெமி விருது பெற்றது."
        ),
        (
            c_mod, t_mod,
            "What was Kavignar Mudiyarasan's original name, and which works did he author?",
            "கவிஞர் முடியரசனின் இயற்பெயர் என்ன? அவர் இயற்றிய நூல்கள் எவை?",
            "Thuraiarasu; Poongodi, Veera Kaaviyam, Kaaviya Paavai", "துரைராசு; பூங்கொடி, வீரகாவியம், காவியப்பாவை",
            [("Raasagopalan; Thaenmazhai", "இராசகோபாலன்; தேன்மழை"), ("Muththaiah; Yesu Kaaviyam", "முத்தையா; இயேசு காவியம்"), ("Arangasami; Ezhiloviyam", "அரங்கசாமி; எழிலோவியம்")],
            "Mudiyarasan (Thuraiarasu) was titled 'கவியரசு' by Kundrakudi Adigalar and authored Poongodi, Veera Kaaviyam, and Kaaviya Paavai.",
            "துரைராசு என்ற இயற்பெயர் கொண்ட முடியரசன் பூங்கொடி, வீரகாவியம், காவியப்பாவை ஆகிய நூல்களை இயற்றினார்."
        ),
        (
            c_mod, t_mod,
            "Who is known as 'Paguththarivu Kavirayar' (Rationalist Poet) and 'Makkal Kavignar' respectively in Tamil film & folk poetry?",
            "'பகுத்தறிவுக் கவிராயர்' மற்றும் 'மக்கள் கவிஞர்' என்று முறையே அழைக்கப்படுபவர்கள் யார்?",
            "Udumalai Narayana Kavi and Pattukkottai Kalyanasundaram", "உடுமலை நாராயணகவி மற்றும் பட்டுக்கோட்டை கல்யாணசுந்தரம்",
            [("Kannadasan and Vaali", "கண்ணதாசன் மற்றும் வாலி"), ("Maruthakaasi and Suradha", "மருதகாசி மற்றும் சுரதா"), ("Pattukkottai Kalyanasundaram and Udumalai Narayana Kavi", "பட்டுக்கோட்டை கல்யாணசுந்தரம் மற்றும் உடுமலை நாராயணகவி")],
            "Udumalai Narayana Kavi is 'Paguththarivu Kavirayar'; Pattukkottai Kalyanasundaram is 'Makkal Kavignar'; A. Maruthakaasi is 'Thirai Kavi Thilagam'.",
            "உடுமலை நாராயணகவி 'பகுத்தறிவுக் கவிராயர்'; பட்டுக்கோட்டை கல்யாணசுந்தரம் 'மக்கள் கவிஞர்' என அழைக்கப்படுகின்றனர்."
        ),
        (
            c_mod, t_mod,
            "Who is regarded as the 'Father of Modern Tamil Short Story' (சிறுகதை மன்னன்), with original name Cho. Viruthaachalam?",
            "'சிறுகதை மன்னன்' என அழைக்கப்படும் எழுத்தாளர் (இயற்பெயர்: சொ. விருத்தாசலம்) யார்?",
            "Pudhumaippiththan", "புதுமைப்பித்தன்",
            [("Jayakanthan", "ஜெயகாந்தன்"), ("Kalki Krishnamurthy", "கல்கி கிருஷ்ணமூர்த்தி"), ("Ki. Rajanarayanan", "கி. ராஜநாராயணன்")],
            "Pudhumaippiththan (Cho. Viruthaachalam, 1906–1948) wrote landmark short stories like 'கடவுளும் கந்தசாமிப் பிள்ளையும்', 'சாபவிமோசனம்', and 'பொன்னகரம்'.",
            "சொ. விருத்தாசலம் என்ற இயற்பெயர் கொண்ட புதுமைப்பித்தன் 'தமிழ் சிறுகதை மன்னன்' எனப் போற்றப்படுகிறார்."
        ),
        (
            c_mod, t_mod,
            "Who authored the novel 'Agal Vilakku' (1961 Sahitya Akademi Award) and 'Thiru.Vi.Ka.'-style epistolary works like 'Thangaiykku' and 'Thambikku'?",
            "'அகல் விளக்கு' (1961 சாகித்திய அகாதெமி விருது), 'தங்கைக்கு', 'தம்பிக்கு' ஆகிய நூல்களை எழுதிய 'தமிழ்நாட்டின் பெர்னாட் ஷா' யார்?",
            "Dr. Mu. Varadarasanar (Mu.Va.)", "டாக்டர் மு. வரதராசனார் (மு.வ.)",
            [("Akhilan", "அகிலன்"), ("Kalki", "கல்கி"), ("Naa. Parthasarathy", "நா. பார்த்தசாரதி")],
            "Dr. Mu. Varadarasanar (former Vice-Chancellor of Madurai University) wrote Agal Vilakku, Kariththundu, Kalloo Kaaviyamoo, and Tamil Ilakkiya Varalaaru.",
            "மு. வரதராசனார் (மு.வ.) 'அகல் விளக்கு' புதினத்திற்காக 1961-இல் சாகித்திய அகாதெமி விருது பெற்றார்."
        ),
        (
            c_mod, t_mod,
            "Which was the VERY FIRST Tamil book to receive the Sahitya Akademi Award (in 1955), and who was its author?",
            "தமிழில் முதன்முதலில் சாகித்திய அகாதெமி விருது (1955) பெற்ற நூல் மற்றும் அதன் ஆசிரியர் யார்?",
            "Thamizh Inbam; Ra.Pi. Sethupillai", "தமிழ் இன்பம்; ரா.பி. சேதுப்பிள்ளை",
            [("Alai Osai; Kalki", "அலை ஓசை; கல்கி"), ("Agal Vilakku; Mu.Va.", "அகல் விளக்கு; மு.வ."), ("Chakravarthi Thirumagan; Rajaji", "சக்கரவர்த்தி திருமகன்; இராஜாஜி")],
            "Sollinshelvar Ra.Pi. Sethupillai's essay collection 'Thamizh Inbam' won the inaugural 1955 Sahitya Akademi Award in Tamil.",
            "'சொல்லின் செல்வர்' ரா.பி. சேதுப்பிள்ளையின் 'தமிழ் இன்பம்' (கட்டுரைத் தொகுப்பு) 1955-இல் முதல் சாகித்திய அகாதெமி விருதைப் பெற்றது."
        ),
        (
            c_mod, t_mod,
            "Match these Sahitya Akademi Award-winning Tamil novels with their authors: 'Alai Osai' (1956), 'Sila Nerangalil Sila Manithargal' (1972), 'Gopallapuraththu Makkal' (1991).",
            "'அலை ஓசை', 'சில நேரங்களில் சில மனிதர்கள்', 'கோபல்லபுரத்து மக்கள்' ஆகிய சாகித்திய அகாதெமி விருது பெற்ற புதினங்களின் ஆசிரியர்கள் முறையே யார்?",
            "Kalki, Jayakanthan, Ki. Rajanarayanan", "கல்கி, ஜெயகாந்தன், கி. ராஜநாராயணன்",
            [("Akhilan, Mu.Va., Ashokamitran", "அகிலன், மு.வ., அசோகமித்திரன்"), ("Jayakanthan, Kalki, Su. Samuthiram", "ஜெயகாந்தன், கல்கி, சு. சமுத்திரம்"), ("Kalki, Pudhumaippiththan, Ki.Ra.", "கல்கி, புதுமைப்பித்தன், கி.ரா.")],
            "Alai Osai (Kalki - 1956), Sila Nerangalil Sila Manithargal (Jayakanthan - 1972), Gopallapuraththu Makkal (Ki. Rajanarayanan - 1991, Karisal literature pioneer).",
            "அலை ஓசை (கல்கி - 1956), சில நேரங்களில் சில மனிதர்கள் (ஜெயகாந்தன் - 1972), கோபல்லபுரத்து மக்கள் (கி. ராஜநாராயணன் - 1991)."
        ),
        (
            c_mod, t_mod,
            "Which Tamil writer received the Jnanpith Award (ஞானபீட விருது) first in 1975 for 'Chiththirappaavai', and who received it second in 2002?",
            "தமிழில் முதன்முதலில் ஞானபீட விருது (1975) பெற்றவர் யார்? இரண்டாவதாகப் பெற்றவர் யார்?",
            "Akhilan (Chiththirappaavai) and Jayakanthan (2002)", "அகிலன் (சித்திரப்பாவை) மற்றும் ஜெயகாந்தன் (2002)",
            [("Mu.Va. and Kalki", "மு.வ. மற்றும் கல்கி"), ("Indira Parthasarathy and Prapanchan", "இந்திரா பார்த்தசாரதி மற்றும் பிரபஞ்சன்"), ("Vairamuthu and S. Ramakrishnan", "வைரமுத்து மற்றும் எஸ். ராமகிருஷ்ணன்")],
            "Akhilan (P.V. Akhilandam) won the Jnanpith Award in 1975 for Chiththirappaavai (and Sahitya Akademi for Vengaiyin Maindhan); Jayakanthan won Jnanpith in 2002.",
            "அகிலன் (1975 - சித்திரப்பாவை) தமிழின் முதல் ஞானபீட விருது பெற்றவர்; ஜெயகாந்தன் (2002) இரண்டாவது ஞானபீட விருது பெற்றவர்."
        ),
        (
            c_mod, t_mod,
            "Who wrote 'Kallikkaattu Ithigaasam' (2003 Sahitya Akademi) and 'Aagaayaththukku Aduththa Veedu' (2006 Sahitya Akademi) respectively?",
            "'கள்ளிக்காட்டு இதிகாசம்' (2003) மற்றும் 'ஆகாயத்துக்கு அடுத்த வீடு' (2006) ஆகிய சாகித்திய அகாதெமி விருது நூல்களின் ஆசிரியர்கள் முறையே யார்?",
            "Vairamuthu and Mu. Metha", "வைரமுத்து மற்றும் மு. மேத்தா",
            [("Abdul Rahman and Erode Tamilanban", "அப்துல் ரகுமான் மற்றும் ஈரோடு தமிழன்பன்"), ("Inkulab and S. Ramakrishnan", "இன்குலாப் மற்றும் எஸ். ராமகிருஷ்ணன்"), ("Mu. Metha and Vairamuthu", "மு. மேத்தா மற்றும் வைரமுத்து")],
            "Vairamuthu won in 2003 for Kallikkaattu Ithigaasam; Mu. Metha won in 2006 for Aagaayaththukku Aduththa Veedu; Abdul Rahman won in 1999 for Aalaapanai.",
            "கள்ளிக்காட்டு இதிகாசம் - வைரமுத்து (2003); ஆகாயத்துக்கு அடுத்த வீடு - மு. மேத்தா (2006); ஆலாபனை - அப்துல் ரகுமான் (1999)."
        ),
        (
            c_mod, t_sch,
            "Who is venerated as 'Thamizh Thaaththaa' (Grandfather of Tamil) for rescuing and printing Sangam palm-leaf manuscripts, and what is his autobiography called?",
            "ஓலைச்சுவடிகளைத் தேடிப் பதிப்பித்ததால் 'தமிழ்த்தாத்தா' எனப் போற்றப்படுபவர் யார்? அவரின் தன்வரலாற்று நூல் எது?",
            "U.Ve. Swaminatha Iyer; En Sarithiram", "உ.வே. சாமிநாதையர்; என் சரித்திரம்",
            [("C.W. Damodaram Pillai; En Kathai", "சி.வை. தாமோதரனார்; என் கதை"), ("Maraimalai Adigal; Vaazhkkai Kurippugal", "மறைமலையடிகள்; வாழ்க்கைக் குறிப்புகள்"), ("Thiru.Vi.Ka.; Vaazhkkai Kurippugal", "திரு.வி.க.; வாழ்க்கைக் குறிப்புகள்")],
            "U.Ve.Sa. (1855–1942, student of Mahavidwan Meenakshi Sundaranar) edited over 90 classics including Seevaga Sinthaamani, Paththuppaattu, Silappathikaaram, and Puranaanooru. His autobiography is 'En Sarithiram'.",
            "உ.வே. சாமிநாதையர் (தமிழ்த்தாத்தா) 90-க்கும் மேற்பட்ட பழந்தமிழ் நூல்களைப் பதிப்பித்தார்; அவரது தன்வரலாறு 'என் சரித்திரம்'."
        ),
        (
            c_mod, t_sch,
            "Who founded the 'Thani Thamizh Iyakkam' (Pure Tamil Movement) in 1916, and what was his original name?",
            "1916-இல் 'தனித்தமிழ் இயக்கத்தை'த் தோற்றுவித்தவர் யார்? அவரின் இயற்பெயர் என்ன?",
            "Maraimalai Adigal; Swami Vedachalam", "மறைமலையடிகள்; சுவாமி வேதாசலம்",
            [("Parithimaarkalaignar; Suryanarayana Sastri", "பரிதிமாற்கலைஞர்; சூரியநாராயண சாஸ்திரி"), ("Devaneya Pavanar; Gnanamuthu", "தேவநேயப் பாவாணர்; ஞானமுத்து"), ("Perunchithiranar; Durai Manickam", "பெருஞ்சித்திரனார்; துரை மாணிக்கம்")],
            "Swami Vedachalam changed his name to Maraimalai Adigal (inspired by his daughter Neelambikai Ammaiyar) and led the Pure Tamil Movement; he authored Kumudhavalli and Pattinappaalai Aaraaychi Urai.",
            "சுவாமி வேதாசலம் தன் பெயரை மறைமலையடிகள் என மாற்றிக்கொண்டு 1916-இல் தனித்தமிழ் இயக்கத்தைத் தொடங்கினார் (நீலாம்பிகை அம்மையார் உறுதுணை)."
        ),
        (
            c_mod, t_sch,
            "Who was originally named V.G. Suryanarayana Sastri, first demanded 'Classical Language' (Semmozhi) status for Tamil, and authored 'Naadaga Iyal'?",
            "வி.கோ. சூரியநாராயண சாஸ்திரி என்ற இயற்பெயர் கொண்டவரும், தமிழைச் செம்மொழி என முதன்முதலில் முழங்கியவருமான தமிழ் அறிஞர் யார்?",
            "Parithimaarkalaignar", "பரிதிமாற்கலைஞர்",
            [("Maraimalai Adigal", "மறைமலையடிகள்"), ("Thiru.Vi.Ka.", "திரு.வி.க."), ("U.Ve.Sa.", "உ.வே.சா.")],
            "Parithimaarkalaignar (1870–1903) wrote Roopavathi, Kalavathi, Naadaga Iyal, and Thamizh Mozhiyin Varalaaru; he earned the title 'Dravida Sastri' from C.W. Damodaram Pillai.",
            "பரிதிமாற்கலைஞர் (வி.கோ. சூரியநாராயண சாஸ்திரி) 'நாடகவியல்', 'தமிழ்மொழியின் வரலாறு' ஆகிய நூல்களை எழுதியவர்; இவருக்கு 'திராவிட சாஸ்திரி' பட்டம் வழங்கியவர் சி.வை. தாமோதரனார்."
        ),
        (
            c_mod, t_sch,
            "Who is hailed as 'Thamizh Thendral' (Breeze of Tamil) and pioneered modern rhythmic Tamil prose through 'Penning Perumai' and 'Manidha Vaazhkkaiyum Gandhiyadigalum'?",
            "'தமிழ்த்தென்றல்' எனப் போற்றப்படுபவரும், 'பெண்ணின் பெருமை', 'மனித வாழ்க்கையும் காந்தியடிகளும்' ஆகிய நூல்களை எழுதியவருமான அறிஞர் யார்?",
            "Thiru.Vi. Kalyanasundaranar (Thiru.Vi.Ka.)", "திரு.வி. கல்யாணசுந்தரனார் (திரு.வி.க.)",
            [("Ra.Pi. Sethupillai", "ரா.பி. சேதுப்பிள்ளை"), ("Mu. Varadarasanar", "மு. வரதராசனார்"), ("Ma.Po. Sivagnanam", "ம.பொ. சிவஞானம்")],
            "Thiru.Vi.Ka. (1883–1953) edited Desabakthan and Navasakthi, and pioneered labour welfare and graceful Tamil prose ('உரைநடை வேந்தர்').",
            "திரு.வி. கல்யாணசுந்தரனார் (தமிழ்த்தென்றல்) தேசபக்தன், நவசக்தி இதழ்களை நடத்தித் தமிழ் உரைநடைக்குப் புதுவளம் சேர்த்தார்."
        ),
        (
            c_mod, t_sch,
            "Who is honored as 'Mozhignayiru' (Sun of Language) and served as Director of the Senthamizh Sorpirappiyal Agaramudhali (Etymological Dictionary) project?",
            "'மொழிஞாயிறு' எனப் போற்றப்படுபவரும், செந்தமிழ்ச் சொற்பிறப்பியல் அகரமுதலித் திட்ட இயக்குநராகப் பணியாற்றியவருமான அறிஞர் யார்?",
            "Devaneya Pavanar", "தேவநேயப் பாவாணர்",
            [("Perunchithiranar", "பெருஞ்சித்திரனார்"), ("Maraimalai Adigal", "மறைமலையடிகள்"), ("Ilakkuvanar", "இலக்குவனார்")],
            "Gnanamuthu Devaneya Pavanar (1902–1981) authored 'Oppiyan Mozhinool', 'Mutharthaaimozhi', and 'Thamizh Varalaaru', proving Tamil's antiquity and independent root system.",
            "மொழிஞாயிறு தேவநேயப் பாவாணர் (உலகத் தமிழ் கழக நிறுவனர்) செந்தமிழ்ச் சொற்பிறப்பியல் அகரமுதலித் திட்ட இயக்குநராகப் பணியாற்றினார்."
        ),
        (
            c_mod, t_sch,
            "Who is titled 'Pavalareru' (original name Durai Manickam), edited 'Thenmozhi' and 'Thamizhchittu', and wrote 'Kaniychaaru'?",
            "'பாவலரேறு' என அழைக்கப்படுபவரும், 'தென்மொழி', 'தமிழ்ச்சிட்டு' இதழ்களை நடத்தி 'கனிச்சாறு' நூலை இயற்றியவருமானவர் யார்?",
            "Perunchithiranar", "பெருஞ்சித்திரனார்",
            [("Devaneya Pavanar", "தேவநேயப் பாவாணர்"), ("Bharathidasan", "பாரதிதாசன்"), ("Mudiyarasan", "முடியரசன்")],
            "Pavalareru Perunchithiranar (Durai Manickam) wrote Kaniychaaru, Koyyaakkani, Paaviyakkoththu, Nooraasiriyam, and Thirukkural Meipporul Urai.",
            "துரை மாணிக்கம் என்ற இயற்பெயர் கொண்ட பாவலரேறு பெருஞ்சித்திரனார் கனிச்சாறு, கொய்யாக்கனி, பாவியக்கொத்து, நூறாசிரியம் ஆகியவற்றை இயற்றினார்."
        ),
        (
            c_mod, t_sch,
            "Who is called 'Silambu Selvar' for his monumental speeches and writings on Silappathikaaram, and wrote the autobiography 'Enathu Poraattam'?",
            "சிலப்பதிகார ஆய்வுக்காக 'சிலம்புச் செல்வர்' எனப் போற்றப்படுபவரும், 'எனது போராட்டம்' என்ற தன்வரலாற்றை எழுதியவருமானவர் யார்?",
            "Ma.Po. Sivagnanam (Ma.Po.Si.)", "ம.பொ. சிவஞானம் (ம.பொ.சி.)",
            [("Thiru.Vi.Ka.", "திரு.வி.க."), ("Ra.Pi. Sethupillai", "ரா.பி. சேதுப்பிள்ளை"), ("M. Karunanidhi", "மு. கருணாநிதி")],
            "Ma.Po.Si. won the 1966 Sahitya Akademi Award for 'Vallalar Kanda Orumaippaadu' and led the border struggle that retained Thiruthani and Madras for Tamil Nadu.",
            "சிலம்புச் செல்வர் ம.பொ. சிவஞானம் 'வள்ளலார் கண்ட ஒருமைப்பாடு' நூலுக்கு 1966-இல் சாகித்திய அகாதெமி விருது பெற்றார்."
        ),
        (
            c_mod, t_sch,
            "Who founded the weekly 'Oru Paisa Thamizhan' (1907) and is regarded as a pioneer of social reform and Tamil journalism in South India?",
            "1907-இல் 'ஒரு பைசாத் தமிழன்' என்ற வார இதழைத் தொடங்கிய சமூக சீர்திருத்த முன்னோடி யார்?",
            "Ayothidasa Pandithar (Kaathavarayan)", "அயோத்திதாசப் பண்டிதர் (காத்தவராயன்)",
            [("Rettamalai Srinivasan", "இரட்டைமலை சீனிவாசன்"), ("Singaravelar", "சிங்காரவேலர்"), ("Periyar E.V.R.", "பெரியார் ஈ.வெ.ரா.")],
            "Ayothidasa Pandithar (1845–1914) launched 'Oru Paisa Thamizhan' (later renamed 'Thamizhan') and founded the Dravida Mahajana Sabha (1891).",
            "காத்தவராயன் என்ற இயற்பெயர் கொண்ட அயோத்திதாசப் பண்டிதர் 1907-இல் 'ஒரு பைசாத் தமிழன்' இதழைத் தொடங்கினார்."
        ),
        (
            c_mod, t_sch,
            "Who authored 'Sadhuragaraadhi' (the first Tamil dictionary in alphabetical order), 'Paramartha Guru Kathai', and reformed Tamil script (எ, ஒ vs ஏ, ஓ)?",
            "தமிழின் முதல் அகராதியான 'சதுரகராதி', 'பரமார்த்த குரு கதை' ஆகியவற்றை எழுதியும் தமிழ் எழுத்துச் சீர்திருத்தம் செய்தவருமான அறிஞர் யார்?",
            "Veeramamunivar (Constanzo Giuseppe Beschi)", "வீரமாமுனிவர் (கான்ஸ்டான்சோ ஜோசப் பெஸ்கி)",
            [("G.U. Pope", "ஜி.யு. போப்"), ("Robert Caldwell", "ராபர்ட் கால்டுவெல்"), ("Ellis", "எல்லிஸ்")],
            "Italian missionary Constanzo Beschi (Veeramamunivar) authored Thembavani, Thonnool Vilakkam, Sadhuragaraadhi (1732), and distinguished குறில்/நெடில் எ-ஏ, ஒ-ஓ.",
            "இத்தாலியிலிருந்து வந்த வீரமாமுனிவர் சதுரகராதி, தேம்பாவணி, தொன்னூல் விளக்கம், பரமார்த்த குரு கதை ஆகியவற்றை இயற்றி எழுத்துச் சீர்திருத்தமும் செய்தார்."
        ),
        (
            c_mod, t_sch,
            "Which foreign Tamil scholar wished to have 'Here lies a Student of Tamil' (இங்கே ஒரு தமிழ் மாணவன் உறங்கிக் கொண்டிருக்கிறான்) inscribed on his gravestone?",
            "தமது கல்லறையில் 'இங்கே ஒரு தமிழ் மாணவன் உறங்கிக் கொண்டிருக்கிறான்' என்று எழுத வேண்டும் என விரும்பிய அயல்நாட்டுத் தமிழறிஞர் யார்?",
            "G.U. Pope", "ஜி.யு. போப்",
            [("Veeramamunivar", "வீரமாமுனிவர்"), ("Robert Caldwell", "ராபர்ட் கால்டுவெல்"), ("Kamil Zvelebil", "கமில் சுவலபில்")],
            "Rev. George Uglow Pope (1820–1908) translated Thirukkural, Thiruvaasagam, and Naladiyar into English and taught Tamil at Oxford.",
            "திருக்குறள், திருவாசகம், நாலடியார் ஆகியவற்றை ஆங்கிலத்தில் மொழிபெயர்த்த ஜி.யு. போப் தம்மை 'தமிழ் மாணவன்' எனக் குறிப்பிட்டுக் கொண்டார்."
        ),
        (
            c_mod, t_sch,
            "Who wrote 'A Comparative Grammar of the Dravidian or South-Indian Family of Languages' (1856), establishing that Tamil is independent of Sanskrit?",
            "1856-இல் 'திராவிட மொழிகளின் ஒப்பிலக்கணம்' என்ற நூலை எழுதித் தமிழ் தனித்தியங்கும் ஆற்றல் கொண்டது என நிறுவியவர் யார்?",
            "Bishop Robert Caldwell", "கால்டுவெல்",
            [("G.U. Pope", "ஜி.யு. போப்"), ("Veeramamunivar", "வீரமாமுனிவர்"), ("F.W. Ellis", "எல்லிஸ்")],
            "Robert Caldwell's 1856 Comparative Grammar scientifically established the Dravidian language family and Tamil's independence from Sanskrit.",
            "கால்டுவெல் 1856-இல் எழுதிய 'திராவிட மொழிகளின் ஒப்பிலக்கணம்' தமிழ் வடமொழித் துணையின்றித் தனித்தியங்கும் ஆற்றல் உடையது என்பதை நிறுவியது."
        ),
        (
            c_mod, t_sch,
            "In which year did the Government of India officially declare Tamil as India's FIRST Classical Language (செம்மொழி)?",
            "இந்திய அரசு தமிழை இந்தியாவின் முதல் செம்மொழியாக (Classical Language) அறிவித்த ஆண்டு எது?",
            "2004 (October 12, 2004)", "2004 (அக்டோபர் 12, 2004)",
            [("2000", "2000"), ("2008", "2008"), ("2010", "2010")],
            "Tamil was declared the first Classical Language of India on October 12, 2004; the Central Institute of Classical Tamil (CICT) is headquartered in Chennai.",
            "2004-ஆம் ஆண்டு அக்டோபர் 12 அன்று இந்திய அரசு தமிழை முதல் செம்மொழியாக அறிவித்தது."
        ),
        (
            c_mod, t_mod,
            "Who wrote the first Tamil novel 'Prathaapa Mudhaliyaar Sarithiram' (1879)?",
            "தமிழின் முதல் புதினமான 'பிரதாப முதலியார் சரித்திரம்' (1879) நூலை எழுதியவர் யார்?",
            "Mayuram Vedanayagam Pillai", "மாயூரம் வேதநாயகம் பிள்ளை",
            [("B.R. Rajam Iyer", "பி.ஆர். இராஜம் ஐயர்"), ("A. Madhaviah", "அ. மாதவையா"), ("Kalki Krishnamurthy", "கல்கி கிருஷ்ணமூர்த்தி")],
            "Mayuram Vedanayagam Pillai wrote Prathaapa Mudhaliyaar Sarithiram (1879), followed by B.R. Rajam Iyer's Kamalambal Sarithiram (1896) and Madhaviah's Padmavathi Sarithiram (1898).",
            "மாயூரம் வேதநாயகம் பிள்ளை 1879-இல் தமிழின் முதல் புதினமான 'பிரதாப முதலியார் சரித்திரம்' எழுதினார்."
        ),
        (
            c_mod, t_mod,
            "Who authored the Tamil drama 'Manonmaniyam' (1891), from which Tamil Nadu's state anthem 'நீராரும் கடலுடுத்த' is taken?",
            "தமிழ்த்தாய் வாழ்த்து ('நீராரும் கடலுடுத்த') இடம்பெற்றுள்ள 'மனோன்மணீயம்' (1891) என்ற நாடக நூலை இயற்றியவர் யார்?",
            "Manonmaniyam P. Sundaram Pillai", "மனோன்மணீயம் பெ. சுந்தரனார்",
            [("Pammal Sambandha Mudhaliyar", "பம்மல் சம்பந்த முதலியார்"), ("Sankaradas Swamigal", "சங்கரதாஸ் சுவாமிகள்"), ("Parithimaarkalaignar", "பரிதிமாற்கலைஞர்")],
            "Prof. P. Sundaram Pillai wrote Manonmaniyam (adapted from Lord Lytton's 'The Secret Way') in 1891.",
            "பேராசிரியர் பெ. சுந்தரனார் 1891-இல் இயற்றிய மனோன்மணீயம் காப்பிய நாடகத்திலிருந்து தமிழ்த்தாய் வாழ்த்து எடுக்கப்பட்டது."
        ),
        (
            c_mod, t_mod,
            "Who is called 'Thamizh Naadaga Thanthai' (Father of Tamil Drama) and who is 'Thamizh Naadaga Thalaimai Aasiriyar'?",
            "'தமிழ் நாடகத் தந்தை' மற்றும் 'தமிழ் நாடகத் தலைமை ஆசிரியர்' என முறையே அழைக்கப்படுபவர்கள் யார்?",
            "Pammal Sambandha Mudhaliyar and Sankaradas Swamigal", "பம்மல் சம்பந்த முதலியார் மற்றும் சங்கரதாஸ் சுவாமிகள்",
            [("Sankaradas Swamigal and Pammal Sambandha Mudhaliyar", "சங்கரதாஸ் சுவாமிகள் மற்றும் பம்மல் சம்பந்த முதலியார்"), ("Parithimaarkalaignar and Sundaram Pillai", "பரிதிமாற்கலைஞர் மற்றும் சுந்தரனார்"), ("Nawab Rajamanickam and T.K. Shanmugam", "நவாப் இராஜமாணிக்கம் மற்றும் தி.க. சண்முகம்")],
            "Pammal Sambandha Mudhaliyar (wrote 94 plays, founded Suguna Vilasa Sabha) is Father of Tamil Drama; Sankaradas Swamigal is Headmaster of Tamil Drama.",
            "பம்மல் சம்பந்த முதலியார் 'தமிழ் நாடகத் தந்தை'; சங்கரதாஸ் சுவாமிகள் 'தமிழ் நாடகத் தலைமை ஆசிரியர்'."
        ),
        (
            c_mod, t_mod,
            "Who is hailed as 'Kuzhandhai Kavignar' (Children's Poet) for his works like 'Malarum Ullam'?",
            "'மலரும் உள்ளம்' உள்ளிட்ட குழந்தை இலக்கியங்களைப் படைத்த 'குழந்தைக் கவிஞர்' யார்?",
            "Azha. Valliappa", "அழ. வள்ளியப்பா",
            [("Poovannan", "பூவண்ணன்"), ("Kavimani", "கவிமணி"), ("Thamizhazhagan", "தமிழழகன்")],
            "Azha. Valliappa ('குழந்தைக் கவிஞர்') authored Malarum Ullam, Paattile Gandhi Kathai, and edited Poonjolai/Gokulam.",
            "அழ. வள்ளியப்பா 'குழந்தைக் கவிஞர்' எனப் போற்றப்படுகிறார்; இவரது 'மலரும் உள்ளம்' புகழ்பெற்ற குழந்தை இலக்கியம்."
        ),
        (
            c_mod, t_mod,
            "Who pioneered Pudhukkavithai (Free Verse) in Tamil through 'Vasanakavithai' (Prose Poetry), and who is called 'Pudhukkavithaiyin Thanthai'?",
            "தமிழில் வசனகவிதையைத் தொடங்கி வைத்தவர் யார்? 'புதுக்கவிதையின் தந்தை' என அழைக்கப்படுபவர் யார்?",
            "Bharathiyar (Vasanakavithai) and Na. Pichamurthy (Father of Pudhukkavithai)", "பாரதியார் (வசனகவிதை) மற்றும் ந. பிச்சமூர்த்தி (புதுக்கவிதையின் தந்தை)",
            [("Bharathidasan and Vairamuthu", "பாரதிதாசன் மற்றும் வைரமுத்து"), ("Mu. Metha and Abdul Rahman", "மு. மேத்தா மற்றும் அப்துல் ரகுமான்"), ("Si.Su. Chellappa and Kalaapriya", "சி.சு. செல்லப்பா மற்றும் கலாப்ரியா")],
            "Bharathiyar introduced Vasanakavithai (inspired by Walt Whitman); Na. Pichamurthy's 'Kaattu Vaaththu' established Pudhukkavithai in Tamil.",
            "பாரதியார் வசனகவிதையைத் தொடங்கி வைத்தார்; ந. பிச்சமூர்த்தி 'புதுக்கவிதையின் தந்தை' எனப் போற்றப்படுகிறார்."
        ),
        (
            c_mod, t_mod,
            "Which Tamil poet won the Sahitya Akademi Award for 'Vanakkam Valluva' (2004) and pioneered Haiku/Senryu/Limerick forms in Tamil?",
            "'வணக்கம் வள்ளுவ' (2004 சாகித்திய அகாதெமி விருது) நூலின் ஆசிரியர் யார்?",
            "Erode Tamilanban", "ஈரோடு தமிழன்பன்",
            [("Abdul Rahman", "அப்துல் ரகுமான்"), ("Sirpi Balasubramaniam", "சிற்பி பாலசுப்பிரமணியம்"), ("Puviyarasu", "புவியரசு")],
            "Erode Tamilanban authored Vanakkam Valluva (2004 Sahitya Akademi), Thamizhoviyam, and Vidiyal Vizhudhugal.",
            "ஈரோடு தமிழன்பன் இயற்றிய 'வணக்கம் வள்ளுவ' கவிதை நூல் 2004-இல் சாகித்திய அகாதெமி விருது பெற்றது."
        ),
        (
            c_mod, t_mod,
            "Who authored 'Sancharam' (2018 Sahitya Akademi Award) and 'Upa Paandavam'?",
            "'சஞ்சாரம்' (2018 சாகித்திய அகாதெமி விருது) மற்றும் 'உப பாண்டவம்' ஆகிய புதினங்களின் ஆசிரியர் யார்?",
            "S. Ramakrishnan", "எஸ். ராமகிருஷ்ணன்",
            [("Su. Venkatesan", "சு. வெங்கடேசன்"), ("Joe D'Cruz", "ஜோ டி குரூஸ்"), ("Vannadasan", "வண்ணதாசன்")],
            "S. Ramakrishnan won the 2018 Sahitya Akademi Award for Sancharam (about Nadaswaram artists); Su. Venkatesan won in 2011 for Kaaval Kottam.",
            "எஸ். ராமகிருஷ்ணனின் 'சஞ்சாரம்' புதினம் 2018-இல் சாகித்திய அகாதெமி விருது பெற்றது."
        ),
        (
            c_mod, t_mod,
            "Who authored 'Kaaval Kottam' (2011 Sahitya Akademi) and 'Velpaari'?",
            "'காவல் கோட்டம்' (2011 சாகித்திய அகாதெமி விருது) மற்றும் 'வேள்பாரி' ஆகிய வரலாற்றுப் புதினங்களை எழுதியவர் யார்?",
            "Su. Venkatesan", "சு. வெங்கடேசன்",
            [("Kalki", "கல்கி"), ("Sandilyan", "சாண்டில்யன்"), ("Poomani", "பூமணி")],
            "Su. Venkatesan wrote Kaaval Kottam (600-year history of Madurai) and Veera Yuga Naayagan Velpaari.",
            "சு. வெங்கடேசன் எழுதிய 'காவல் கோட்டம்' 2011-இல் சாகித்திய அகாதெமி விருது பெற்றது."
        ),
        (
            c_mod, t_sch,
            "Who translated the Tamil classic 'Silappathikaaram' and edited 'Tholkappiyam' for the first time in print (1847–1868)?",
            "தொல்காப்பியம், கலித்தொகை, வீரசோழியம் உள்ளிட்ட பழந்தமிழ் நூல்களை முதன்முதலில் அச்சில் பதிப்பித்த 'பதிப்புலகின் முன்னோடி' யார்?",
            "C.W. Damodaram Pillai", "சி.வை. தாமோதரனார்",
            [("U.Ve. Swaminatha Iyer", "உ.வே. சாமிநாதையர்"), ("Arumuga Navalar", "ஆறுமுக நாவலர்"), ("Mayilai Seeni Venkatasamy", "மயிலை சீனி. வேங்கடசாமி")],
            "C.W. Damodaram Pillai (Jaffna) was the first graduate of Madras University and pioneered printing of Tholkappiyam, Kalithogai, and Choolamani.",
            "சி.வை. தாமோதரனார் தொல்காப்பியம், கலித்தொகை, சூளாமணி ஆகியவற்றை முதன்முதலில் பதிப்பித்த பதிப்புலக முன்னோடி."
        ),
        (
            c_mod, t_sch,
            "Who is praised as 'Vasananadai Kaivandha Vallaalar' (Master of Tamil Prose) by Parithimaarkalaignar?",
            "பரிதிமாற்கலைஞரால் 'வசனநடை கைவந்த வல்லாளர்' எனப் பாராட்டப்பட்டவர் யார்?",
            "Arumuga Navalar", "ஆறுமுக நாவலர்",
            [("Thiru.Vi.Ka.", "திரு.வி.க."), ("Maraimalai Adigal", "மறைமலையடிகள்"), ("Veeramamunivar", "வீரமாமுனிவர்")],
            "Arumuga Navalar of Jaffna standardized modern Tamil prose, punctuation marks, and published Tirukkural with Parimelazhagar's commentary.",
            "யாழ்ப்பாணம் ஆறுமுக நாவலர் தமிழ் உரைநடையில் நிறுத்தக்குறிகளைச் சீரமைத்தவர்; இவரைப் பரிதிமாற்கலைஞர் 'வசனநடை கைவந்த வல்லாளர்' என்றார்."
        ),
        (
            c_mod, t_mod,
            "Which renowned Tamil historian and epigraphist authored 'Samanamum Thamizhum', 'Baudhamum Thamizhum', and 'Maraindhu Pona Thamizh Noolgal'?",
            "'சமணமும் தமிழும்', 'பௌத்தமும் தமிழும்', 'கிறித்துவமும் தமிழும்' ஆகிய ஆய்வு நூல்களை எழுதிய வரலாற்று அறிஞர் யார்?",
            "Mayilai Seeni. Venkatasamy", "மயிலை சீனி. வேங்கடசாமி",
            [("K.A. Nilakanta Sastri", "கே.ஏ. நீலகண்ட சாஸ்திரி"), ("T.P. Meenakshisundaram", "தெ.பொ. மீனாட்சிசுந்தரனார்"), ("M. Raghava Iyengar", "மு. இராகவையங்கார்")],
            "Mayilai Seeni. Venkatasamy was an eminent Tamil epigraphist and historian who wrote Samanamum Thamizhum, Baudhamum Thamizhum, and Maraindhu Pona Thamizh Noolgal.",
            "மயிலை சீனி. வேங்கடசாமி சமணமும் தமிழும், பௌத்தமும் தமிழும், மறைந்துபோன தமிழ் நூல்கள் ஆகிய ஆய்வு நூல்களை எழுதினார்."
        ),
        (
            c_mod, t_mod,
            "Who authored 'Paanjali Sabadham' in 2 parts and 5 sargams (412 verses) as an allegory for India's freedom struggle?",
            "இந்திய விடுதலைப் போராட்டத்தை உருவகப்படுத்தி 2 பாகங்கள், 5 சருக்கங்கள், 412 பாடல்களாக 'பாஞ்சாலி சபதம்' இயற்றியவர் யார்?",
            "Mahakavi Subramania Bharathiyar", "மகாகவி சுப்பிரமணிய பாரதியார்",
            [("Bharathidasan", "பாரதிதாசன்"), ("Villipuththooraar", "வில்லிபுத்தூரார்"), ("Kavimani", "கவிமணி")],
            "Bharathiyar adapted Vyasa's Mahabharata episode into Paanjaali Sabadham (Part 1: 1912, Part 2: 1924) symbolizing Mother India's liberation.",
            "பாரதியார் வியாச பாரதத்தைத் தழுவி இந்திய விடுதலையை உணர்த்தும் விதமாகப் பாஞ்சாலி சபதத்தை இயற்றினார்."
        ),
        (
            c_mod, t_sch,
            "Who wrote 'Kuraloviyam', 'Sanga Thamizh', and 'Nenjukku Needhi' and received the 'Kalaignar' title?",
            "'குறளோவியம்', 'சங்கத்தமிழ்', 'தொல்காப்பியப் பூங்கா' மற்றும் 'நெஞ்சுக்கு நீதி' ஆகிய நூல்களை எழுதியவர் யார்?",
            "M. Karunanidhi", "மு. கருணாநிதி",
            [("C.N. Annadurai", "சி.என். அண்ணாதுரை"), ("Ma.Po. Sivagnanam", "ம.பொ. சிவஞானம்"), ("K. Anbazhagan", "க. அன்பழகன்")],
            "M. Karunanidhi authored Kuraloviyam, Sanga Thamizh, Tholkappiya Poonga, Poompuhar, and his multi-volume autobiography Nenjukku Needhi.",
            "மு. கருணாநிதி குறளோவியம், சங்கத்தமிழ், தொல்காப்பியப் பூங்கா, நெஞ்சுக்கு நீதி ஆகிய நூல்களை எழுதினார்."
        ),
    ]
    return _build_section(rows)


# ============================================================================
# SECTION 6: TAMIL PEDAGOGY (தமிழ் கற்பித்தல் முறைகள்) - 26 Questions
# ============================================================================
def _pedagogy_questions() -> list[dict]:
    c_ped = "Tamil Pedagogy (தமிழ் கற்பித்தல் முறைகள்)"
    t_ped = "Samacheer Kalvi Class 6-10 Tamil - Pedagogy: தமிழ் கற்பித்தல் முறைகள்"

    rows = [
        (
            c_ped, t_ped,
            "What is the natural psychological sequence of acquiring the four fundamental language skills (LSRW)?",
            "மொழித் திறன்களைக் கற்றுக்கொள்ளும் இயல்பான உளவியல் வரிசை எது?",
            "Listening, Speaking, Reading, Writing (கேட்டல், பேசுதல், படித்தல், எழுதுதல்)", "கேட்டல், பேசுதல், படித்தல், எழுதுதல்",
            [("Reading, Writing, Listening, Speaking", "படித்தல், எழுதுதல், கேட்டல், பேசுதல்"), ("Speaking, Listening, Writing, Reading", "பேசுதல், கேட்டல், எழுதுதல், படித்தல்"), ("Writing, Reading, Speaking, Listening", "எழுதுதல், படித்தல், பேசுதல், கேட்டல்")],
            "A child naturally acquires language in the order: Listening (கேட்டல்) -> Speaking (பேசுதல்) -> Reading (படித்தல்) -> Writing (எழுதுதல்).",
            "மொழி கற்றலின் இயல்பான வரிசை: கேட்டல் -> பேசுதல் -> படித்தல் -> எழுதுதல்."
        ),
        (
            c_ped, t_ped,
            "Among the four language skills, which two are Receptive Skills (உட்கொள்ளும் திறன்கள்) and which two are Productive/Expressive Skills (வெளிப்படுத்தும் திறன்கள்)?",
            "நான்கு மொழித் திறன்களுள் உட்கொள்ளும் திறன்கள் (Receptive) மற்றும் வெளிப்படுத்தும் திறன்கள் (Productive) முறையே எவை?",
            "Listening & Reading (Receptive); Speaking & Writing (Productive)", "கேட்டல், படித்தல் (உட்கொள்ளும் திறன்கள்); பேசுதல், எழுதுதல் (வெளிப்படுத்தும் திறன்கள்)",
            [("Listening & Speaking (Receptive); Reading & Writing (Productive)", "கேட்டல், பேசுதல்; படித்தல், எழுதுதல்"), ("Speaking & Reading (Receptive); Listening & Writing (Productive)", "பேசுதல், படித்தல்; கேட்டல், எழுதுதல்"), ("Writing & Listening (Receptive); Reading & Speaking (Productive)", "எழுதுதல், கேட்டல்; படித்தல், பேசுதல்")],
            "Listening and Reading receive information (உட்கொள்ளும் திறன்கள்); Speaking and Writing produce/express ideas (வெளிப்படுத்தும் திறன்கள்).",
            "கேட்டலும் படித்தலும் கருத்துகளை உள்வாங்கும் திறன்கள்; பேசுதலும் எழுதுதலும் கருத்துகளை வெளிப்படுத்தும் திறன்கள்."
        ),
        (
            c_ped, t_ped,
            "Which language skill is considered the foundation for all other language skills (மொழித்திறன்களுக்கெல்லாம் அடிப்படை)?",
            "பிற மொழித் திறன்கள் அனைத்திற்கும் அடிப்படையாக விளங்கும் திறன் எது?",
            "Listening skill (கேட்டல் திறன்)", "கேட்டல் திறன்",
            [("Writing skill", "எழுதுதல் திறன்"), ("Reading skill", "படித்தல் திறன்"), ("Grammar memorization", "இலக்கண மனப்பாடம்")],
            "Effective listening (கேட்டல்) is the primary foundation upon which accurate pronunciation, speaking, reading, and writing develop.",
            "திருத்தமான ஒலிப்பும், பேச்சும், வாசிப்பும், எழுத்தும் உருவாக அடித்தளமாக அமைவது கேட்டல் திறன் ('செல்வத்துள் செல்வம் செவிச்செல்வம்')."
        ),
        (
            c_ped, t_ped,
            "What is the primary objective of Loud Reading (வாய்விட்டுப் படித்தல்) in primary and upper-primary Tamil classes?",
            "தொடக்க மற்றும் நடுநிலை வகுப்புகளில் 'வாய்விட்டுப் படித்தலின்' (Loud Reading) முதன்மை நோக்கம் என்ன?",
            "Developing accurate pronunciation, intonation, pause, and eliminating hesitation", "திருத்தமான உச்சரிப்பு, ஏற்ற இறக்கம், நிறுத்தக்குறி அறிந்து படித்தல் மற்றும் கூச்சம் நீக்குதல்",
            [("Increasing reading speed silently", "வேகமாக மனதிற்குள் படித்தல்"), ("Memorizing grammar rules", "இலக்கண விதிகளை மனப்பாடம் செய்தல்"), ("Copying notes quickly", "விரைவாகக் குறிப்பெடுத்தல்")],
            "Loud reading helps teachers diagnose pronunciation/Mayangoli errors and trains students in proper modulation and fluency.",
            "வாய்விட்டுப் படித்தல் மூலம் மாணவர்களின் உச்சரிப்புப் பிழைகள், மயங்கொலிப் பிழைகளை ஆசிரியர் கண்டறிந்து திருத்த முடியும்."
        ),
        (
            c_ped, t_ped,
            "What is the primary objective of Silent Reading (வாய்மூடிப் படித்தல் / ஆழ்ந்த வாசிப்பு) in upper-primary and high school classes?",
            "உயர்நிலை வகுப்புகளில் 'வாய்மூடிப் படித்தலின்' (Silent Reading) முதன்மை நோக்கம் எது?",
            "Rapid comprehension, concentration, and independent self-study", "பொருளை ஆழமாகவும் விரைவாகவும் புரிந்துகொள்ளுதல் மற்றும் சுயகற்றல்",
            [("Improving voice projection", "குரல் வளத்தை மேம்படுத்துதல்"), ("Practicing stage drama", "நாடகப் பயிற்சி செய்தல்"), ("Correcting handwriting", "கையெழுத்தைத் திருத்துதல்")],
            "Silent reading saves energy, increases reading speed, deepens comprehension, and fosters lifelong reading habits.",
            "வாய்மூடிப் படித்தல் நேரத்தையும் ஆற்றலையும் மிச்சப்படுத்தி, கருத்துகளை விரைவாகவும் ஆழமாகவும் புரிந்துகொள்ள உதவுகிறது."
        ),
        (
            c_ped, t_ped,
            "What is the difference between Intensive Reading (ஆழ்ந்த படிப்பு) and Extensive Reading (அகன்ற படிப்பு)?",
            "ஆழ்ந்த படிப்புக்கும் (Intensive Reading) அகன்ற படிப்புக்கும் (Extensive Reading) உள்ள வேறுபாடு என்ன?",
            "Intensive reading focuses on detailed mastery of language/grammar in a short text; Extensive reading focuses on overall pleasure and general comprehension of longer texts", "ஆழ்ந்த படிப்பு சொல், இலக்கணம், நுட்பமான பொருளை ஆழமாகக் கற்பது; அகன்ற படிப்பு மகிழ்ச்சிக்காகவும் பொதுக்கருத்து அறியவும் விரைந்து படிப்பது",
            [("Intensive reading is only for stories; Extensive is only for grammar", "ஆழ்ந்த படிப்பு கதைகளுக்கு மட்டும்; அகன்ற படிப்பு இலக்கணத்திற்கு மட்டும்"), ("Both have the exact same goal", "இரண்டிற்கும் ஒரே நோக்கம்"), ("Extensive reading requires memorizing every word", "அகன்ற படிப்பில் ஒவ்வொரு சொல்லையும் மனப்பாடம் செய்ய வேண்டும்")],
            "Intensive reading = prose textbook (உரைநடை); Extensive reading = supplementary reader (துணைப்பாடம் / கதை நூல்கள்).",
            "பாடநூல் உரைநடை ஆழ்ந்த படிப்பிற்கும், துணைப்பாடம் மற்றும் நூலகக் கதை நூல்கள் அகன்ற படிப்பிற்கும் (விரிவான வாசிப்பு) உரியவை."
        ),
        (
            c_ped, t_ped,
            "Which method of teaching Tamil Grammar (இலக்கணம்) moves from 'Specific Examples to General Rule' (எடுத்துக்காட்டிலிருந்து விதிக்குச் செல்லுதல்)?",
            "பல எடுத்துக்காட்டுகளைக் கூறி, அவற்றிலிருந்து மாணவர்களே இலக்கண விதியைக் கண்டறியச் செய்யும் முறை எது?",
            "Inductive Method (விதிவருமுறை)", "விதிவருமுறை",
            [("Deductive Method (விதிவிளக்குமுறை)", "விதிவிளக்குமுறை"), ("Lecture Method (விரிவுரை முறை)", "விரிவுரை முறை"), ("Rote Method (மனப்பாட முறை)", "மனப்பாட முறை")],
            "In Vidhivarumurai (Inductive Method), examples are presented first and learners generalize the rule; it is psychological and best for school students.",
            "எடுத்துக்காட்டுகளிலிருந்து விதிக்குச் செல்லும் 'விதிவருமுறை' உளவியல் அடிப்படையிலானது; மாணவர் மையக் கற்றலுக்கு மிகவும் சிறந்தது."
        ),
        (
            c_ped, t_ped,
            "Which method of teaching Grammar states the grammatical rule FIRST and then gives examples (விதியிலிருந்து எடுத்துக்காட்டுக்குச் செல்லுதல்)?",
            "இலக்கண விதியை முதலில் கூறிவிட்டுப் பின்னர் எடுத்துக்காட்டுகளை விளக்கும் முறை எது?",
            "Deductive Method (விதிவிளக்குமுறை)", "விதிவிளக்குமுறை",
            [("Inductive Method (விதிவருமுறை)", "விதிவருமுறை"), ("Play-way Method", "விளையாட்டு முறை"), ("Project Method", "திட்ட முறை")],
            "Vidhivilakkumurai (Deductive Method) is time-saving and useful for higher classes/revision, though less engaging for beginners.",
            "விதியை முதலில் கூறிப் பின்னர் எடுத்துக்காட்டுகளைத் தருவது விதிவிளக்குமுறை; இது உயர் வகுப்புகளுக்கும் திருப்புதலுக்கும் ஏற்றது."
        ),
        (
            c_ped, t_ped,
            "What is the primary aim of teaching Poetry (செய்யுள் கற்பித்தல்) in Tamil?",
            "தமிழில் செய்யுள் கற்பித்தலின் (Poetry Teaching) முதன்மை நோக்கம் என்ன?",
            "Aesthetic appreciation, emotional enjoyment, rhythm, and noble values", "பொருள் நயம், ஓசை நயம், கற்பனை நயம் உணர்ந்து இன்புறுதல் மற்றும் பண்பு வளர்த்தல்",
            [("Teaching punctuation rules", "நிறுத்தக்குறி விதிகளைக் கற்பித்தல்"), ("Practicing letter writing", "கடிதம் எழுதப் பயிற்சி அளித்தல்"), ("Increasing silent reading speed", "வாய்மூடிப் படித்தல் வேகத்தைக் கூட்டுதல்")],
            "Poetry teaching aims at emotional and aesthetic appreciation (நயம் பாராட்டுதல்), NOT mechanical grammatical dissection.",
            "செய்யுள் கற்பித்தலின் முதன்மை நோக்கம் உணர்ச்சி நயம், ஓசை நயம், சொல் நயம் ஆகியவற்றை மாணவர்கள் துய்த்து மகிழ்வதே ஆகும்."
        ),
        (
            c_ped, t_ped,
            "What is the primary aim of teaching Prose (உரைநடை கற்பித்தல்) in Tamil?",
            "தமிழில் உரைநடை கற்பித்தலின் முதன்மை நோக்கம் எது?",
            "Vocabulary enrichment, comprehension, sentence construction, and clear expression", "சொற்களஞ்சியப் பெருக்கம், கருத்துணர்தல், வாக்கிய அமைப்பு மற்றும் தெளிவான கருத்து வெளிப்பாடு",
            [("Singing poems with rhythm", "பாடல்களை இசையுடன் பாடுதல்"), ("Memorizing prosody formulas", "யாப்பு வாய்பாடுகளை மனப்பாடம் செய்தல்"), ("Acting on stage only", "மேடை நடிப்பு மட்டும்")],
            "Prose teaching builds active and passive vocabulary, comprehension skills, and logical written/oral expression.",
            "மாணவர்களின் சொற்களஞ்சியத்தைப் பெருக்குவதும், கருத்துகளைத் தெளிவாகப் புரிந்துகொண்டு வெளிப்படுத்தச் செய்வதும் உரைநடை கற்பித்தலின் நோக்கம்."
        ),
        (
            c_ped, t_ped,
            "What is the primary aim of teaching Supplementary Reader (துணைப்பாடம் கற்பித்தல்)?",
            "துணைப்பாடம் (Supplementary Reader) கற்பித்தலின் முக்கிய நோக்கம் எது?",
            "Developing silent reading habit, reading for pleasure, and self-learning", "வாய்மூடிப் படிக்கும் பழக்கம், நூலக வாசிப்பு ஆர்வம் மற்றும் சுயகற்றல் திறனை வளர்த்தல்",
            [("Teaching detailed Sandhi rules", "புணர்ச்சி விதிகளை விரிவாகக் கற்பித்தல்"), ("Dictation testing only", "சொல்வதெழுதல் தேர்வு மட்டும்"), ("Memorizing every paragraph word-for-word", "ஒவ்வொரு பத்தியையும் மனப்பாடம் செய்தல்")],
            "Supplementary lessons encourage rapid extensive reading, imagination, and independent enjoyment of stories/biographies.",
            "துணைப்பாடம் கற்பித்தல் மாணவர்களிடம் அகன்ற வாசிப்புப் பழக்கத்தையும், இலக்கிய ஆர்வத்தையும், சுயமாகப் படிக்கும் திறனையும் வளர்க்கிறது."
        ),
        (
            c_ped, t_ped,
            "Which method is MOST effective for teaching Drama (நாடகம்) in a Tamil classroom?",
            "வகுப்பறையில் நாடகப் பாடத்தைக் கற்பிக்க மிகச் சிறந்த முறை எது?",
            "Role-play / Dramatization Method (நடிப்பு முறை)", "நடிப்பு முறை (பாத்திரமேற்று நடித்தல்)",
            [("Lecture Method", "விரிவுரை முறை"), ("Deductive Method", "விதிவிளக்குமுறை"), ("Silent Reading Method", "வாய்மூடிப் படிக்கும் முறை")],
            "Dramatization (பாத்திரமேற்று நடித்தல்) brings dialogues, emotions, and voice modulation alive for learners.",
            "மாணவர்களைப் பாத்திரமேற்று உரையாடச் செய்யும் நடிப்பு முறை நாடகப் பாடத்தை உயிரோட்டத்துடன் கற்பிக்கச் சிறந்தது."
        ),
        (
            c_ped, t_ped,
            "A student repeatedly writes 'பலம்' instead of 'பழம்' and 'வலை' instead of 'வாழை'. What type of language error is this?",
            "ஒரு மாணவர் 'பழம்' என்பதற்குப் பதிலாக 'பலம்' என்றும், 'மலை' என்பதற்குப் பதிலாக 'மழை' என்றும் எழுதுவது எவ்வகைப் பிழை?",
            "Mayangoli error (மயங்கொலிப் பிழை)", "மயங்கொலிப் பிழை",
            [("Sandhi error (சந்திப் பிழை)", "சந்திப் பிழை"), ("Tense error (காலப் பிழை)", "காலப் பிழை"), ("Case error (வேற்றுமைப் பிழை)", "வேற்றுமைப் பிழை")],
            "Confusing ல/ள/ழ, ண/ன/ந, or ர/ற is a Mayangoli error, best remediated through auditory discrimination, articulation practice (இடப்பிறப்பு), and minimal-pair drills.",
            "ல-ள-ழ, ண-ன-ந, ர-ற ஆகிய எழுத்துகளை மாற்றி எழுதுவது மயங்கொலிப் பிழை; இதனை ஒலிப்புப் பயிற்சி மற்றும் பொருள் வேறுபாட்டுப் பயிற்சி மூலம் நீக்கலாம்."
        ),
        (
            c_ped, t_ped,
            "A student omits Vallinam doubling where required (writing 'படித்து பார்த்தான்' instead of 'படித்துப் பார்த்தான்'). What error is this?",
            "'படித்துப் பார்த்தான்' என்பதை 'படித்து பார்த்தான்' என வல்லொற்று இல்லாமல் எழுதுவது எவ்வகைப் பிழை?",
            "Sandhi / Ottru error (சந்திப் பிழை / ஒற்றுப் பிழை)", "சந்திப் பிழை (ஒற்றுப் பிழை)",
            [("Mayangoli error", "மயங்கொலிப் பிழை"), ("Thinai error", "திணைப் பிழை"), ("Paal error", "பால் பிழை")],
            "Omitting or misplacing Vallinam consonants (க், ச், த், ப்) between words is called Sandhi/Ottru error (ஒற்றுப் பிழை).",
            "வல்லினம் மிகும் இடங்களில் ஒற்று இடாமல் எழுதுவதும் மிகா இடங்களில் இடுவதும் சந்திப் பிழை (ஒற்றுப் பிழை) எனப்படும்."
        ),
        (
            c_ped, t_ped,
            "What is the best classroom activity to improve spelling accuracy and listening attention simultaneously in Tamil?",
            "மாணவர்களின் கேட்டல் கவனத்தையும் எழுத்துப்பிழையின்றி எழுதும் திறனையும் ஒருசேர வளர்க்கும் சிறந்த பயிற்சி எது?",
            "Dictation (சொல்வதெழுதல்)", "சொல்வதெழுதல்",
            [("Copy writing only (பார்த்து எழுதுதல்)", "பார்த்து எழுதுதல் மட்டும்"), ("Silent reading", "வாய்மூடிப் படித்தல்"), ("Reciting poems", "செய்யுள் ஒப்புவித்தல்")],
            "Dictation (சொல்வதெழுதல்) integrates careful listening, phonemic discrimination (Mayangoli), and orthographic accuracy.",
            "சொல்வதெழுதல் பயிற்சி கேட்டல் திறன், மயங்கொலி வேறுபாடு அறிதல் மற்றும் பிழையின்றி எழுதுதல் ஆகியவற்றை ஒருசேர வளர்க்கிறது."
        ),
        (
            c_ped, t_ped,
            "Which type of Essay (கட்டுரை) gives students guided outlines/hints before moving to independent composition?",
            "மாணவர்களுக்குக் குறிப்புச் சட்டகம் (குறிப்புகள்) கொடுத்து எழுதப் பழக்கும் கட்டுரை வகை எது?",
            "Guided Composition (வழிகாட்டிக் கட்டுரை)", "வழிகாட்டிக் கட்டுரை",
            [("Free Composition (கட்டற்ற கட்டுரை)", "கட்டற்ற கட்டுரை"), ("Descriptive Essay only", "வருணனைக் கட்டுரை மட்டும்"), ("Literary Criticism", "இலக்கியத் திறனாய்வு")],
            "Guided composition (வழிகாட்டிக் கட்டுரை) scaffolds upper-primary students before progressing to free composition (கட்டற்ற கட்டுரை).",
            "குறிப்புச் சட்டகம், வினாக்கள் அல்லது படங்கள் மூலம் வழிகாட்டி எழுதச் செய்வது வழிகாட்டிக் கட்டுரை; இது கட்டற்ற கட்டுரைக்கு அடித்தளமாகும்."
        ),
        (
            c_ped, t_ped,
            "In Continuous and Comprehensive Evaluation (CCE), what is the purpose of Formative Assessment (வளரறி மதிப்பீடு - FA)?",
            "தொடர் மற்றும் முழுமையான மதிப்பீட்டில் 'வளரறி மதிப்பீட்டின்' (Formative Assessment) நோக்கம் என்ன?",
            "Continuous monitoring during teaching to give feedback and improve learning", "கற்றல்-கற்பித்தல் நிகழும்போதே மாணவர்களின் முன்னேற்றத்தை அறிந்து பின்னூட்டம் அளித்து மேம்படுத்துதல்",
            [("Awarding final annual grades only", "ஆண்டு இறுதி மதிப்பெண் வழங்குவது மட்டும்"), ("Ranking students competitively", "மாணவர்களைத் தரவரிசைப்படுத்துவது மட்டும்"), ("Replacing classroom teaching", "வகுப்பறைக் கற்பித்தலை மாற்றுவது")],
            "Formative Assessment (FA) is diagnostic and ongoing ('Assessment FOR learning'), while Summative Assessment (SA - தொகுத்தறி மதிப்பீடு) evaluates achievement at term-end ('Assessment OF learning').",
            "கற்பித்தலின் இடையிடையே மாணவர்களின் கற்றல் இடர்ப்பாடுகளைக் கண்டறிந்து உடனுக்குடன் திருத்தி மேம்படுத்துவது வளரறி மதிப்பீடு (FA)."
        ),
        (
            c_ped, t_ped,
            "What is the primary purpose of Diagnostic Testing (குறையறித் தேர்வு) followed by Remedial Teaching (குறைதீர் கற்பித்தல்)?",
            "குறையறித் தேர்வு (Diagnostic Test) மற்றும் குறைதீர் கற்பித்தல் (Remedial Teaching) ஆகியவற்றின் முதன்மை நோக்கம் என்ன?",
            "Identifying specific learning gaps/errors and providing targeted individualized support", "மாணவர்களின் குறிப்பிட்ட கற்றல் குறைபாடுகளைக் கண்டறிந்து அவற்றை நீக்கத் தனிப்பட்ட பயிற்சி அளித்தல்",
            [("Punishing low scorers", "குறைந்த மதிப்பெண் எடுத்தவர்களைத் தண்டித்தல்"), ("Accelerating syllabus completion", "பாடத்திட்டத்தை விரைந்து முடித்தல்"), ("Conducting public exams", "பொதுத்தேர்வு நடத்துதல்")],
            "Diagnostic tests pinpoint exact difficulties (e.g., Mayangoli or Sandhi errors), and remedial teaching addresses those specific gaps.",
            "மாணவர்களிடம் உள்ள குறிப்பிட்ட கற்றல் இடர்ப்பாடுகளைக் கண்டறிவது குறையறித் தேர்வு; அவற்றைக் களைவதற்கு அளிக்கப்படும் சிறப்புப் பயிற்சி குறைதீர் கற்பித்தல்."
        ),
        (
            c_ped, t_ped,
            "Which of the following is an Audio-Visual Teaching Aid (ஒலி-ஒளித் துணைக்கருவி) for Tamil teaching?",
            "தமிழ் கற்பித்தலில் பயன்படும் ஒலி-ஒளித் துணைக்கருவி (Audio-Visual Aid) எது?",
            "Educational video / Television / Smartboard film", "கல்வித் தொலைக்காட்சி / காணொளி / திறன்பலகை (Smartboard)",
            [("Radio / Tape recorder", "வானொலி / ஒலிப்பதிவு நாடா"), ("Flashcards / Charts", "மின்னட்டைகள் / விளக்கப்படங்கள்"), ("Blackboard only", "கரும்பலகை மட்டும்")],
            "Radio is Audio-only; charts/flashcards are Visual-only; educational videos/smartboards engage both hearing and sight (Audio-Visual).",
            "வானொலி-ஒலிக்கருவி; விளக்கப்படம்-ஒளிக்கருவி; தொலைக்காட்சி மற்றும் காணொளி ஆகியவை ஒலி-ஒளித் துணைக்கருவிகள்."
        ),
        (
            c_ped, t_ped,
            "According to the Herbartian steps of Lesson Planning (பாடத்திட்டம்), what is the correct sequence?",
            "ஹெர்பார்ட் பாடத்திட்ட (Lesson Plan) படிநிலைகளின் சரியான வரிசை எது?",
            "Motivation -> Presentation -> Recapitulation -> Evaluation/Follow-up", "ஆயத்தப்படுத்துதல் (தூண்டல்) -> பாடப்பொருள் வழங்குதல் -> தொகுத்துக் கூறல் -> மதிப்பீடு & தொடர்பணி",
            [("Evaluation -> Motivation -> Presentation -> Follow-up", "மதிப்பீடு -> தூண்டல் -> வழங்குதல் -> தொடர்பணி"), ("Presentation -> Evaluation -> Motivation -> Summary", "வழங்குதல் -> மதிப்பீடு -> தூண்டல் -> தொகுத்தல்"), ("Homework -> Evaluation -> Presentation -> Motivation", "வீட்டுப்பாடம் -> மதிப்பீடு -> வழங்குதல் -> தூண்டல்")],
            "An effective Tamil lesson plan starts with Motivation/Previous Knowledge (முன்னறிவு/தூண்டல்), moves to Presentation (கற்பித்தல்), Recapitulation (மீள்பார்வை), and ends with Evaluation & Follow-up.",
            "முன்னறிவுச் சோதனை/தூண்டல் -> பாடப்பொருள் வழங்குதல் -> தொகுத்துக் கூறல் -> மதிப்பீடு மற்றும் தொடர்பணி என்பதே சரியான பாடத்திட்ட வரிசை."
        ),
        (
            c_ped, t_ped,
            "What is the main advantage of teaching through the Mother Tongue (தாய்மொழி வழிக் கல்வி) in school education?",
            "பள்ளிக் கல்வியில் தாய்மொழி வழிக் கற்பித்தலின் முதன்மைப் பயன் என்ன?",
            "Natural concept comprehension, creative thinking, and fearless expression", "கருத்துகளை இயல்பாகப் புரிந்துகொள்ளுதல், படைப்பாற்றல் மற்றும் அச்சமின்றித் தன் கருத்துகளை வெளிப்படுத்துதல்",
            [("Eliminating the need to learn other languages", "பிற மொழிகளைக் கற்கத் தேவையின்மை"), ("Reducing textbook length", "பாடநூலின் அளவைக் குறைத்தல்"), ("Focusing only on memorization", "மனப்பாடத்தை மட்டும் ஊக்குவித்தல்")],
            "UNESCO, NCF 2005, and NEP 2020 affirm that mother-tongue instruction strengthens conceptual clarity, cognitive growth, and expressive confidence.",
            "தாய்மொழி வழிக் கல்வி சிந்தனைத் தெளிவையும், கற்பனைத் திறனையும், அச்சமற்ற கருத்து வெளிப்பாட்டையும் வளர்க்கிறது."
        ),
        (
            c_ped, t_ped,
            "In Micro-teaching (நுண்ணிலைக் கற்பித்தல்), what is the typical duration of a single practice teaching session for one specific skill?",
            "நுண்ணிலைக் கற்பித்தலில் (Micro-teaching) ஒரு குறிப்பிட்ட கற்பித்தல் திறனைப் பயிற்சி செய்ய ஆகும் வழக்கமான நேரம் எவ்வளவு?",
            "5 to 6 minutes (small group of 5–10 peers)", "5 முதல் 6 நிமிடங்கள் (5–10 மாணவர் குழு)",
            [("45 minutes (full class)", "45 நிமிடங்கள் (முழு வகுப்பு)"), ("90 minutes", "90 நிமிடங்கள்"), ("1 minute only", "1 நிமிடம் மட்டும்")],
            "Micro-teaching (developed by Dwight Allen) scales down class size (5–10), time (5–6 min), and content to master one teaching skill at a time (Teach -> Feedback -> Re-plan -> Re-teach -> Re-feedback).",
            "நுண்ணிலைக் கற்பித்தலில் 5-6 நிமிடங்களில் 5-10 மாணவர்களைக் கொண்டு ஒரு குறிப்பிட்ட கற்பித்தல் திறன் மட்டும் பயிற்சி செய்யப்படுகிறது."
        ),
        (
            c_ped, t_ped,
            "Which question type in a Tamil achievement test eliminates scorer bias and ensures 100% objectivity?",
            "தமிழ் அடைவுத் தேர்வில் மதிப்பீட்டாளர் சார்புநிலையை நீக்கி முழுமையான புறவயத்தன்மையை (Objectivity) உறுதி செய்யும் வினா வகை எது?",
            "Objective-type / Multiple-Choice Questions (புறவய வினாக்கள்)", "புறவய வினாக்கள் (பலவுள் தெரிவு வினாக்கள்)",
            [("Essay-type questions (கட்டுரை வினாக்கள்)", "கட்டுரை வினாக்கள்"), ("Open-ended oral questions", "வாய்மொழி விரிவான வினாக்கள்"), ("Unstructured assignments", "கட்டமைக்கப்படாத ஒப்படைப்புகள்")],
            "Objective questions (MCQs, match, fill-in-the-blanks) ensure uniform, unbiased scoring and wide syllabus coverage.",
            "புறவய வினாக்கள் (MCQ, பொருத்துக) மதிப்பீட்டாளர் சார்புநிலையைத் தவிர்த்து, பாடப்பகுதி முழுவதையும் சோதிக்க உதவுகின்றன."
        ),
        (
            c_ped, t_ped,
            "Which quality of a good Tamil handwriting (நல்ல கையெழுத்து) is most important for young learners?",
            "மாணவர்களின் நல்ல கையெழுத்திற்கு இருக்க வேண்டிய மிக முக்கியப் பண்புகள் யாவை?",
            "Legibility, uniform letter size, proper spacing, and correct letter formation", "தெளிவு, சீரான எழுத்தளவு, சொற்களுக்கிடையே சரியான இடைவெளி மற்றும் பிழையற்ற வரிவடிவம்",
            [("Writing as fast as possible even if unreadable", "படிக்க முடியாவிட்டாலும் மிக வேகமாக எழுதுதல்"), ("Using decorative calligraphy in exams", "தேர்வுகளில் அலங்கார எழுத்துகளைப் பயன்படுத்துதல்"), ("Writing without leaving spaces between words", "சொற்களுக்கிடையே இடைவெளி விடாமல் எழுதுதல்")],
            "Clear letter shape, uniform proportion, adequate spacing between words, and neat alignment define good handwriting.",
            "தெளிவான வரிவடிவம், சீரான அளவு, சொற்களுக்கு இடையே தகுந்த இடைவெளி ஆகியவை நல்ல கையெழுத்தின் அடிப்படைப் பண்புகள்."
        ),
        (
            c_ped, t_ped,
            "In Bloom's Taxonomy applied to Tamil language learning, asking students to write an original poem on 'Nature' assesses which cognitive level?",
            "ப்ளூமின் கற்றல் நோக்க வகைப்பாட்டில் (Bloom's Taxonomy) மாணவர்களை 'இயற்கை' குறித்துத் தாமாகப் புதிய கவிதை எழுதச் சொல்வது எந்த நிலையைச் சோதிக்கிறது?",
            "Creating / Synthesis (படைத்தல் / உருவாக்குதல்)", "படைத்தல் (உருவாக்குதல்)",
            [("Remembering (நினைவுகூர்தல்)", "நினைவுகூர்தல்"), ("Understanding (புரிந்துகொள்ளுதல்)", "புரிந்துகொள்ளுதல்"), ("Recalling definitions", "வரையறைகளை மீட்டெடுத்தல்")],
            "Composing an original poem or story demonstrates the highest cognitive level: Creating (படைப்பாற்றல்).",
            "புதிய கவிதை அல்லது கதை படைப்பது ப்ளூமின் வகைப்பாட்டின் உயர்ந்த நிலையான 'படைத்தல்' (Creating) திறனை அளவிடுகிறது."
        ),
        (
            c_ped, t_ped,
            "What is the best pedagogical approach when a student speaks in a regional Tamil dialect (வட்டார வழக்கு) inside the classroom?",
            "வகுப்பறையில் ஒரு மாணவர் தனது வட்டார வழக்கில் (Regional Dialect) பேசும்போது ஆசிரியர் எவ்வாறு அணுக வேண்டும்?",
            "Respect the student's dialect warmly and gradually guide them toward standard written Tamil (பொதுத்தமிழ்)", "மாணவரின் வட்டார வழக்கை மதித்துப் பாராட்டி, படிப்படியாகப் பொதுத்தமிழ் (எழுத்துத்தமிழ்) வடிவத்திற்கு வழிகாட்டுதல்",
            [("Scold the student in front of the class", "வகுப்பறையின் முன் மாணவரைக் கண்டித்தல்"), ("Forbid the student from speaking in class", "வகுப்பில் பேச அனுமதி மறுத்தல்"), ("Deduct marks immediately", "உடனடியாக மதிப்பெண் குறைத்தல்")],
            "Inclusive language pedagogy respects the learner's home dialect while scaffolding standard Tamil for academic reading and writing.",
            "மாணவரின் வட்டார வழக்கை மதித்து அவர்களின் தன்னம்பிக்கையைக் காத்தபடி, படிப்படியாகப் பொதுத்தமிழ் நடைக்குக் கொண்டு வருவதே சிறந்த கற்பித்தல் அணுகுமுறை."
        ),
    ]
    return _build_section(rows)


def generate_questions() -> list[dict]:
    """Return all unique bilingual TNTET Paper 2 Tamil MCQs (>= 270)."""
    questions: list[dict] = []
    questions.extend(_ezhuththu_questions())
    questions.extend(_sol_questions())
    questions.extend(_porul_yaappu_ani_questions())
    questions.extend(_ilakkiyam_questions())
    questions.extend(_modern_scholars_questions())
    questions.extend(_pedagogy_questions())
    return questions
