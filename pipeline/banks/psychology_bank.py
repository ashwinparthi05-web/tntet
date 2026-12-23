"""
TNTET Paper 2 Child Development & Pedagogy (Psychology) Question Bank.

Generates 340+ unique, schema-compliant bilingual (English + Tamil) MCQs
covering all 10 TRB CDP Units with both hand-crafted conceptual/factual items
and structured programmatic scenario/calculation items.
"""

from banks.common import make_mcq
from syllabus import CDP_UNITS


def _q(
    unit_key: str,
    chapter: str,
    q_en: str,
    q_ta: str,
    correct_en: str,
    correct_ta: str,
    distractors: list[tuple[str, str]],
    exp_en: str,
    exp_ta: str,
) -> dict:
    return make_mcq(
        subject="Psychology",
        chapter=chapter,
        anticipated_tag=CDP_UNITS[unit_key],
        q_en=q_en,
        q_ta=q_ta,
        correct_en=correct_en,
        correct_ta=correct_ta,
        distractors=distractors,
        exp_en=exp_en,
        exp_ta=exp_ta,
    )


def _handcrafted_units_1_to_5() -> list[dict]:
    items = []

    # =========================================================================
    # UNIT I: NATURE OF EDUCATIONAL PSYCHOLOGY
    # =========================================================================
    u1 = "Unit I"
    c1 = "Unit I: Nature of Educational Psychology"

    items.extend([
        _q(
            u1, c1,
            "The word 'Psychology' is derived from two Greek words 'Psyche' and 'Logos', which originally meant:",
            "'சைக்காலஜி' (Psychology) என்ற சொல் 'சைக்கி' மற்றும் 'லோகோஸ்' என்ற இரு கிரேக்கச் சொற்களிலிருந்து பெறப்பட்டது; இதன் மூலப் பொருள்:",
            "Study of the Soul", "ஆன்மாவைப் பற்றிய அறிவியல்",
            [
                ("Study of Behaviour", "நடத்தையைப் பற்றிய அறிவியல்"),
                ("Study of Consciousness", "நனவு நிலையைப் பற்றிய அறிவியல்"),
                ("Study of the Brain", "மூளையைப் பற்றிய அறிவியல்"),
            ],
            "In Greek, 'Psyche' means soul and 'Logos' means study or science. Modern psychology later evolved to mean the scientific study of behaviour and mental processes.",
            "கிரேக்க மொழியில் 'சைக்கி' என்றால் ஆன்மா என்றும் 'லோகோஸ்' என்றால் அறிவியல் அல்லது ஆய்வு என்றும் பொருள். பின்னர் உளவியல் என்பது நடத்தையின் அறிவியலாக வளர்ச்சியடைந்தது.",
        ),
        _q(
            u1, c1,
            "Who established the first experimental psychology laboratory in Leipzig, Germany in 1879?",
            "1879 ஆம் ஆண்டு ஜெர்மனியின் லிப்சிக் நகரில் முதல் பரிசோதனை உளவியல் ஆய்வகத்தை நிறுவியவர் யார்?",
            "Wilhelm Wundt", "வில்ஹெல்ம் வுண்ட்",
            [
                ("William James", "வில்லியம் ஜேம்ஸ்"),
                ("John B. Watson", "ஜான் பி. வாட்சன்"),
                ("Sigmund Freud", "சிக்மண்ட் பிராய்ட்"),
            ],
            "Wilhelm Wundt founded the first psychology laboratory at the University of Leipzig in 1879, earning him the title 'Father of Experimental Psychology'.",
            "வில்ஹெல்ம் வுண்ட் 1879-இல் லிப்சிக் பல்கலைக்கழகத்தில் முதல் உளவியல் ஆய்வகத்தை நிறுவினார்; இதனால் இவர் 'பரிசோதனை உளவியலின் தந்தை' என அழைக்கப்படுகிறார்.",
        ),
        _q(
            u1, c1,
            "Which school of psychology emphasized breaking down conscious experience into basic elements through introspection?",
            "அகநோக்கு முறையின் மூலம் நனவு அனுபவத்தை அடிப்படைக் கூறுகளாகப் பிரித்து ஆராய்வதை வலியுறுத்திய உளவியல் பிரிவு எது?",
            "Structuralism", "கட்டமைப்பியல் (Structuralism)",
            [
                ("Functionalism", "செயல்பாட்டியல் (Functionalism)"),
                ("Behaviourism", "நடத்தையியல் (Behaviourism)"),
                ("Gestalt Psychology", "கெஸ்டால்ட் உளவியல்"),
            ],
            "Structuralism, pioneered by Wilhelm Wundt and E.B. Titchener, sought to analyze the structure of the mind into sensations, images, and feelings via introspection.",
            "வில்ஹெல்ம் வுண்ட் மற்றும் டிச்சனர் ஆகியோரால் வளர்க்கப்பட்ட கட்டமைப்பியல், அகநோக்கு முறை வழியாக மனத்தின் அடிப்படைக் கூறுகளை ஆராய்ந்தது.",
        ),
        _q(
            u1, c1,
            "Who is considered the father of American Functionalism and author of 'Principles of Psychology' (1890)?",
            "அமெரிக்க செயல்பாட்டியலின் தந்தையாகவும் 'Principles of Psychology' (1890) என்ற நூலின் ஆசிரியராகவும் கருதப்படுபவர் யார்?",
            "William James", "வில்லியம் ஜேம்ஸ்",
            [
                ("E.B. Titchener", "இ.பி. டிச்சனர்"),
                ("Ivan Pavlov", "இவான் பாவ்லோவ்"),
                ("Max Wertheimer", "மேக்ஸ் வெர்தைமர்"),
            ],
            "William James founded Functionalism, focusing on how mental processes help organisms adapt to their environment, and published 'Principles of Psychology' in 1890.",
            "வில்லியம் ஜேம்ஸ் செயல்பாட்டியலைத் தோற்றுவித்தார்; 1890-இல் 'Principles of Psychology' நூலை வெளியிட்டார்.",
        ),
        _q(
            u1, c1,
            "'Give me a dozen healthy infants... and I'll guarantee to take any one at random and train him to become any type of specialist.' Who made this famous Behaviourist statement?",
            "'எனக்கு ஒரு டஜன் ஆரோக்கியமான குழந்தைகளைக் கொடுங்கள்; அவர்களில் யாரை வேண்டுமானாலும் எந்தத் துறை நிபுணராகவும் உருவாக்கிக் காட்டுகிறேன்' என்ற புகழ்பெற்ற நடத்தையியல் கூற்றைக் கூறியவர் யார்?",
            "John B. Watson", "ஜான் பி. வாட்சன்",
            [
                ("B.F. Skinner", "பி.எஃப். ஸ்கின்னர்"),
                ("E.L. Thorndike", "இ.எல். தார்ண்டைக்"),
                ("Albert Bandura", "ஆல்பர்ட் பண்டுரா"),
            ],
            "John B. Watson, the founder of Behaviourism, emphasized the supreme role of environment and conditioning in shaping human behaviour.",
            "நடத்தையியலின் தந்தையான ஜான் பி. வாட்சன், மனித நடத்தையை உருவாக்குவதில் சூழல் மற்றும் நிபந்தனைப்படுத்தலின் முதன்மைப் பங்கை வலியுறுத்தினார்.",
        ),
        _q(
            u1, c1,
            "The Gestalt psychology principle 'The whole is greater than the sum of its parts' was founded by:",
            "'முழுமையானது அதன் பகுதிகளின் கூடுதலை விடப் பெரியது' என்ற கெஸ்டால்ட் உளவியல் கோட்பாட்டைத் தோற்றுவித்தவர் யார்?",
            "Max Wertheimer", "மேக்ஸ் வெர்தைமர்",
            [
                ("Sigmund Freud", "சிக்மண்ட் பிராய்ட்"),
                ("Carl Rogers", "கார்ல் ரோஜர்ஸ்"),
                ("Wilhelm Wundt", "வில்ஹெல்ம் வுண்ட்"),
            ],
            "Max Wertheimer, along with Wolfgang Kohler and Kurt Koffka, founded Gestalt psychology in Germany, emphasizing holistic perception and insight.",
            "மேக்ஸ் வெர்தைமர், கோலர் மற்றும் கோஃப்கா ஆகியோருடன் இணைந்து ஜெர்மனியில் கெஸ்டால்ட் உளவியலைத் தோற்றுவித்தார்.",
        ),
        _q(
            u1, c1,
            "Which method of educational psychology is considered the most scientific and reliable because it establishes cause-and-effect relationships?",
            "காரண-காரியத் தொடர்பை (Cause-and-effect) நிறுவுவதால் கல்வி உளவியலில் மிகவும் அறிவியல் பூர்வமானதும் நம்பகமானதுமான முறை எது?",
            "Experimental Method", "பரிசோதனை முறை",
            [
                ("Introspection Method", "அகநோக்கு முறை"),
                ("Anecdotal Method", "நிகழ்வுப் பதிவு முறை"),
                ("Interview Method", "நேர்காணல் முறை"),
            ],
            "The Experimental Method manipulates an independent variable under controlled conditions to observe its effect on a dependent variable, establishing causality.",
            "பரிசோதனை முறையில் கட்டுப்படுத்தப்பட்ட சூழலில் சாரா மாறியை மாற்றிச் சார்ந்த மாறியின் விளைவை அளவிடுவதால் காரண-காரியத் தொடர்பு துல்லியமாக நிறுவப்படுகிறது.",
        ),
        _q(
            u1, c1,
            "In an educational experiment studying the effect of a new teaching method on students' maths scores, the 'new teaching method' is the:",
            "புதிய கற்பித்தல் முறை மாணவர்களின் கணித மதிப்பெண்களில் ஏற்படுத்தும் விளைவை ஆராயும் பரிசோதனையில் 'புதிய கற்பித்தல் முறை' என்பது:",
            "Independent Variable", "சாரா மாறி (Independent Variable)",
            [
                ("Dependent Variable", "சார்ந்த மாறி (Dependent Variable)"),
                ("Intervening Variable", "இடைநிலை மாறி"),
                ("Constant Variable", "மாறிலி மாறி"),
            ],
            "The independent variable is the factor intentionally manipulated by the experimenter (teaching method), whereas maths scores are the dependent variable.",
            "ஆய்வாளரால் திட்டமிட்டு மாற்றப்படும் காரணி (கற்பித்தல் முறை) சாரா மாறி எனப்படும்; அதன் விளைவாக அளக்கப்படும் மதிப்பெண்கள் சார்ந்த மாறி ஆகும்.",
        ),
        _q(
            u1, c1,
            "What is the major limitation of the Introspection Method in child psychology?",
            "குழந்தை உளவியலில் அகநோக்கு முறையின் (Introspection Method) முக்கியக் குறைபாடு என்ன?",
            "It is subjective and cannot be applied to young children or animals", "இது அகநிலை சார்ந்தது; சிறு குழந்தைகள் மற்றும் விலங்குகளுக்குப் பயன்படுத்த முடியாது",
            [
                ("It requires expensive laboratory equipment", "இதற்கு விலையுயர்ந்த ஆய்வகக் கருவிகள் தேவை"),
                ("It can only be used in large groups", "இதைப் பெரிய குழுக்களில் மட்டுமே பயன்படுத்த முடியும்"),
                ("It completely ignores mental processes", "இது மனச் செயல்பாடுகளை முற்றிலும் புறக்கணிக்கிறது"),
            ],
            "Introspection requires looking within one's own mind and reporting verbally; hence it is subjective, unverifiable, and unusable with infants, animals, or mentally disturbed persons.",
            "அகநோக்கு முறை தன் மனத்தைத் தானே உற்றுநோக்கி விவரிப்பதாகும்; எனவே இது அகநிலை சார்ந்தது மற்றும் சிறு குழந்தைகள், விலங்குகளுக்குப் பொருந்தாது.",
        ),
        _q(
            u1, c1,
            "Which research method involves an in-depth, comprehensive investigation of a single problem child or gifted student over time?",
            "ஒரு பிரச்சினைக்குரிய மாணவர் அல்லது மீத்திறன் மாணவரைப் பற்றி ஆழமாகவும் முழுமையாகவும் ஆராயும் முறை எது?",
            "Case Study Method", "தனியாள் ஆய்வு முறை (Case Study Method)",
            [
                ("Survey Method", "கணக்கெடுப்பு முறை"),
                ("Cross-sectional Method", "குறுக்குவெட்டு முறை"),
                ("Experimental Method", "பரிசோதனை முறை"),
            ],
            "The Case Study (clinical) method gathers exhaustive biographical, medical, family, and academic history of an individual to diagnose and remediate issues.",
            "தனியாள் ஆய்வு முறை ஒரு தனிநபரின் குடும்பம், உடல்நலம், கல்வி மற்றும் உளவியல் வரலாற்றை முழுமையாகத் திரட்டிப் பிரச்சினைகளுக்குத் தீர்வு காண உதவுகிறது.",
        ),
        _q(
            u1, c1,
            "Studying the same group of children repeatedly at ages 5, 10, and 15 to track developmental changes is called the:",
            "ஒரே குழுக் குழந்தைகளை 5, 10 மற்றும் 15 வயதுகளில் தொடர்ந்து ஆய்வு செய்து வளர்ச்சி மாற்றங்களைக் கண்டறியும் முறை:",
            "Longitudinal Method", "நெடுங்கால ஆய்வு முறை (Longitudinal Method)",
            [
                ("Cross-sectional Method", "குறுக்குவெட்டு ஆய்வு முறை"),
                ("Introspection Method", "அகநோக்கு முறை"),
                ("Sociometric Method", "சமூக அளவியல் முறை"),
            ],
            "A longitudinal study follows the same cohort of participants over an extended period, whereas a cross-sectional study compares different age groups at one point in time.",
            "நெடுங்கால ஆய்வு முறை ஒரே குழுவை நீண்ட காலத்திற்குத் தொடர்ந்து ஆராய்கிறது; குறுக்குவெட்டு முறை வெவ்வேறு வயதுக் குழுக்களை ஒரே நேரத்தில் ஒப்பிடுகிறது.",
        ),
        _q(
            u1, c1,
            "Who defined Educational Psychology as 'that branch of psychology which deals with teaching and learning'?",
            "'கல்வி உளவியல் என்பது கற்றல் மற்றும் கற்பித்தலைப் பற்றி ஆராயும் உளவியலின் ஒரு கிளை' என வரையறுத்தவர் யார்?",
            "B.F. Skinner", "பி.எஃப். ஸ்கின்னர்",
            [
                ("Crow and Crow", "க்ரோ மற்றும் க்ரோ"),
                ("E.A. Peel", "இ.ஏ. பீல்"),
                ("J.B. Watson", "ஜே.பி. வாட்சன்"),
            ],
            "B.F. Skinner defined Educational Psychology concisely as the branch of psychology dealing with teaching and learning.",
            "பி.எஃப். ஸ்கின்னர் கல்வி உளவியலைக் கற்றல் மற்றும் கற்பித்தலுடன் தொடர்புடைய உளவியல் பிரிவு எனச் சுருக்கமாக வரையறுத்தார்.",
        ),
        _q(
            u1, c1,
            "Who is widely regarded as the 'Father of Educational Psychology'?",
            "'கல்வி உளவியலின் தந்தை' எனப் பரவலாகக் கருதப்படுபவர் யார்?",
            "E.L. Thorndike", "இ.எல். தார்ண்டைக்",
            [
                ("Jean Piaget", "ஜீன் பியாஜே"),
                ("Sigmund Freud", "சிக்மண்ட் பிராய்ட்"),
                ("Abraham Maslow", "ஆபிரகாம் மாஸ்லோ"),
            ],
            "Edward Lee Thorndike authored the first textbook of Educational Psychology (1903) and formulated the laws of learning, earning him the title Father of Educational Psychology.",
            "எட்வர்ட் லீ தார்ண்டைக் 1903-இல் முதல் கல்வி உளவியல் பாடநூலை எழுதியதுடன் கற்றல் விதிகளையும் உருவாக்கியதால் 'கல்வி உளவியலின் தந்தை' எனப்படுகிறார்.",
        ),
        _q(
            u1, c1,
            "Which school of psychology is known as the 'Third Force' in psychology, emphasizing free will and self-actualization?",
            "சுதந்திர விருப்பம் மற்றும் தன்னிறைவை வலியுறுத்தி உளவியலின் 'மூன்றாவது சக்தி' (Third Force) என அழைக்கப்படும் பிரிவு எது?",
            "Humanistic Psychology", "மனிதநேய உளவியல் (Humanistic Psychology)",
            [
                ("Psychoanalysis", "உளப்பகுப்பாய்வு"),
                ("Behaviourism", "நடத்தையியல்"),
                ("Structuralism", "கட்டமைப்பியல்"),
            ],
            "Humanistic Psychology, led by Abraham Maslow and Carl Rogers, emerged as the 'Third Force' alongside Psychoanalysis and Behaviourism.",
            "ஆபிரகாம் மாஸ்லோ மற்றும் கார்ல் ரோஜர்ஸ் ஆகியோரால் வளர்க்கப்பட்ட மனிதநேய உளவியல், உளப்பகுப்பாய்வு மற்றும் நடத்தையியலுக்கு அடுத்தபடியாக மூன்றாவது சக்தி எனப்படுகிறது.",
        ),
        _q(
            u1, c1,
            "Observing a child's spontaneous play behaviour in a school playground without interfering is an example of:",
            "பள்ளி விளையாட்டு மைதானத்தில் குழந்தையின் இயல்பான விளையாட்டு நடத்தையைத் தலையிடாமல் கவனிப்பது எதற்கு எடுத்துக்காட்டு?",
            "Naturalistic Observation", "இயற்கை உற்றுநோக்கல் (Naturalistic Observation)",
            [
                ("Controlled Observation", "கட்டுப்படுத்தப்பட்ட உற்றுநோக்கல்"),
                ("Introspection", "அகநோக்கு"),
                ("Clinical Experiment", "மருத்துவப் பரிசோதனை"),
            ],
            "Naturalistic observation records behaviour in its natural, real-world setting without artificial manipulation or interference.",
            "செயற்கைக் கட்டுப்பாடுகள் இன்றி இயல்பான சூழலில் நடத்தையை உற்றுநோக்கிப் பதிவு செய்வதே இயற்கை உற்றுநோக்கல் ஆகும்.",
        ),
    ])

    # =========================================================================
    # UNIT II: HUMAN GROWTH AND DEVELOPMENT
    # =========================================================================
    u2 = "Unit II"
    c2 = "Unit II: Human Growth and Development"

    items.extend([
        _q(
            u2, c2,
            "Which statement accurately distinguishes 'Growth' from 'Development'?",
            "'வளர்ச்சி' (Growth) மற்றும் 'முன்னேற்றம்' (Development) ஆகியவற்றைச் சரியாக வேறுபடுத்தும் கூற்று எது?",
            "Growth is quantitative and stops at maturity; development is qualitative and lifelong", "வளர்ச்சி அளவு சார்ந்தது, முதிர்ச்சியில் நின்றுவிடும்; முன்னேற்றம் தரம் சார்ந்தது, வாழ்நாள் முழுவதும் தொடரும்",
            [
                ("Growth is lifelong; development stops at adolescence", "வளர்ச்சி வாழ்நாள் முழுவதும் தொடரும்; முன்னேற்றம் குமரப்பருவத்தில் நின்றுவிடும்"),
                ("Growth is purely qualitative; development is purely physical", "வளர்ச்சி தரம் சார்ந்தது; முன்னேற்றம் உடல் சார்ந்தது மட்டுமே"),
                ("Growth and development are identical terms with no difference", "வளர்ச்சியும் முன்னேற்றமும் வேறுபாடில்லாத ஒரே பொருள் கொண்டவை"),
            ],
            "Growth refers to measurable quantitative increases in height, weight, and size that plateau at maturity, while development encompasses progressive qualitative changes from womb to tomb.",
            "வளர்ச்சி என்பது உயரம், எடை போன்ற அளவிடக்கூடிய உடல் மாற்றங்களைக் குறிக்கும்; முன்னேற்றம் என்பது கருவறை முதல் கல்லறை வரை நிகழும் தரமான ஒட்டுமொத்த மாற்றங்களைக் குறிக்கும்.",
        ),
        _q(
            u2, c2,
            "The principle of 'Cephalocaudal' development states that physical development proceeds:",
            "'தலை-கால் வளர்ச்சி விதி' (Cephalocaudal principle) உடல் வளர்ச்சி எவ்வாறு நிகழ்கிறது எனக் கூறுகிறது?",
            "From head to toe", "தலையிலிருந்து கால் நோக்கி",
            [
                ("From the centre of the body outward to extremities", "உடலின் மையத்திலிருந்து வெளிப்புறம் நோக்கி"),
                ("From toes upward to the head", "காலிலிருந்து தலை நோக்கி"),
                ("From specific movements to general movements", "குறிப்பிட்ட இயக்கங்களிலிருந்து பொது இயக்கங்கள் நோக்கி"),
            ],
            "Cephalocaudal means head-to-tail: infants gain control over their head and neck first, then trunk, and finally legs for walking.",
            "தலை-கால் விதிப்படி குழந்தை முதலில் தலை மற்றும் கழுத்துப் பகுதியிலும், பின்னர் இடுப்பிலும், இறுதியில் கால்களிலும் கட்டுப்பாட்டைப் பெறுகிறது.",
        ),
        _q(
            u2, c2,
            "A baby first uses the whole arm to swipe at a toy before learning to pick it up with thumb and forefinger. This illustrates:",
            "ஒரு குழந்தை முதலில் முழுக் கையால் பொம்மையைப் பிடிக்க முயன்று, பின்னர் கட்டைவிரல் மற்றும் ஆள்காட்டி விரலால் பிடிக்கக் கற்றுக்கொள்வது எதைக் காட்டுகிறது?",
            "Proximodistal principle (and general-to-specific progression)", "மைய-விளிம்பு விதி (மற்றும் பொதுவிலிருந்து சிறப்பு நோக்கிய வளர்ச்சி)",
            [
                ("Cephalocaudal principle", "தலை-கால் விதி"),
                ("Discontinuity of development", "தொடர்ச்சியற்ற வளர்ச்சி"),
                ("Uniform rate of development", "சீரான வளர்ச்சி வேகம்"),
            ],
            "Proximodistal development proceeds from the central axis of the body outward to the extremities (shoulder -> arm -> hand -> fine finger control).",
            "மைய-விளிம்பு விதிப்படி உடலின் மையப்பகுதியிலிருந்து வெளிப்புற விரல்கள் நோக்கியும், பொது இயக்கத்திலிருந்து நுண்ணிய இயக்கங்கள் நோக்கியும் வளர்ச்சி நிகழ்கிறது.",
        ),
        _q(
            u2, c2,
            "Which developmental stage is commonly referred to by educational psychologists as the 'Gang Age'?",
            "கல்வி உளவியலாளர்களால் 'கூட்டாளிப் பருவம்' (Gang Age) எனப் பொதுவாக அழைக்கப்படும் வளர்ச்சிப் பருவம் எது?",
            "Later Childhood (6 to 12 years)", "பிற்காலக் குழந்தைப் பருவம் (6 முதல் 12 வயது)",
            [
                ("Infancy (0 to 2 years)", "குழவிப் பருவம் (0 முதல் 2 வயது)"),
                ("Early Childhood (2 to 6 years)", "முற்காலக் குழந்தைப் பருவம் (2 முதல் 6 வயது)"),
                ("Early Adulthood (20 to 30 years)", "இளம் வயதுப் பருவம் (20 முதல் 30 வயது)"),
            ],
            "Later childhood (6–12 years) is called the Gang Age because children form strong same-sex peer groups, value group loyalty, and engage in team games.",
            "பிற்காலக் குழந்தைப் பருவத்தில் (6-12 வயது) குழந்தைகள் ஒத்த வயது நண்பர் குழுக்களுடன் இணைந்து விளையாடுவதாலும் குழு விசுவாசத்தை மதிப்பதாலும் இது கூட்டாளிப் பருவம் எனப்படுகிறது.",
        ),
        _q(
            u2, c2,
            "Who famously described Adolescence as 'a period of great stress and strain, storm and strife'?",
            "குமரப்பருவத்தை 'மிகுந்த மன அழுத்தம், நெருக்கடி, புயல் மற்றும் போராட்டம் நிறைந்த பருவம்' எனக் குறிப்பிட்டவர் யார்?",
            "G. Stanley Hall", "ஜி. ஸ்டான்லி ஹால்",
            [
                ("Arnold Gesell", "அர்னால்ட் கெசல்"),
                ("Robert Havighurst", "ராபர்ட் ஹாவிகர்ஸ்ட்"),
                ("Jean Piaget", "ஜீன் பியாஜே"),
            ],
            "G. Stanley Hall, known as the Father of Adolescent Psychology, wrote the landmark book 'Adolescence' (1904) describing it as a period of 'storm and stress'.",
            "குமரப்பருவ உளவியலின் தந்தையான ஜி. ஸ்டான்லி ஹால் 1904-இல் எழுதிய 'Adolescence' நூலில் இப்பருவத்தைப் புயலும் போராட்டமும் நிறைந்த பருவம் என்றார்.",
        ),
        _q(
            u2, c2,
            "How many pairs of chromosomes are present in a normal human body cell?",
            "ஒரு சாதாரண மனித உடல் செல்லில் எத்தனை ஜோடி குரோமோசோம்கள் உள்ளன?",
            "23 pairs (46 chromosomes)", "23 ஜோடிகள் (46 குரோமோசோம்கள்)",
            [
                ("22 pairs (44 chromosomes)", "22 ஜோடிகள் (44 குரோமோசோம்கள்)"),
                ("24 pairs (48 chromosomes)", "24 ஜோடிகள் (48 குரோமோசோம்கள்)"),
                ("46 pairs (92 chromosomes)", "46 ஜோடிகள் (92 குரோமோசோம்கள்)"),
            ],
            "Normal human somatic cells contain 23 pairs (46) of chromosomes: 22 pairs of autosomes and 1 pair of sex chromosomes (XX in females, XY in males).",
            "சாதாரண மனித உடல் செல்களில் 23 ஜோடி (46) குரோமோசோம்கள் உள்ளன; இவற்றில் 22 ஜோடி ஆட்டோசோம்களும் 1 ஜோடி பால் குரோமோசோம்களும் (XX/XY) அடங்கும்.",
        ),
        _q(
            u2, c2,
            "According to Robert Woodworth, human development is the:",
            "ராபர்ட் உட்வொர்த்தின் கூற்றுப்படி, மனித வளர்ச்சி என்பது:",
            "Product of Heredity and Environment (D = H × E)", "மரபு மற்றும் சூழலின் பெருக்கற்பலன் (D = H × E)",
            [
                ("Sum of Heredity and Environment (D = H + E)", "மரபு மற்றும் சூழலின் கூடுதல் (D = H + E)"),
                ("Result of Heredity alone", "மரபின் விளைவு மட்டுமே"),
                ("Result of Environment alone", "சூழலின் விளைவு மட்டுமே"),
            ],
            "Woodworth emphasized that heredity and environment interact multiplicatively (like length and breadth of a rectangle) rather than additively.",
            "மரபும் சூழலும் கூட்டலாக அல்லாமல் செவ்வகத்தின் நீளமும் அகலமும் போல பெருக்கற்பலனாக இணைந்து வளர்ச்சியைத் தீர்மானிக்கின்றன என உட்வொர்த் கூறினார்.",
        ),
        _q(
            u2, c2,
            "Who proposed the concept of 'Developmental Tasks' specific to each stage of human life?",
            "மனித வாழ்வின் ஒவ்வொரு பருவத்திற்கும் உரிய 'வளர்ச்சி சார்ந்த பணிகள்' (Developmental Tasks) என்ற கருத்தை முன்வைத்தவர் யார்?",
            "Robert J. Havighurst", "ராபர்ட் ஜே. ஹாவிகர்ஸ்ட்",
            [
                ("Arnold Gesell", "அர்னால்ட் கெசல்"),
                ("G. Stanley Hall", "ஜி. ஸ்டான்லி ஹால்"),
                ("Sigmund Freud", "சிக்மண்ட் பிராய்ட்"),
            ],
            "Robert Havighurst defined a developmental task as a task arising at a specific period of life whose successful achievement leads to happiness and success with later tasks.",
            "வாழ்வின் குறிப்பிட்ட பருவத்தில் நிறைவேற்றப்பட வேண்டிய வளர்ச்சிப் பணிகளை ராபர்ட் ஹாவிகர்ஸ்ட் வரையறுத்தார்.",
        ),
        _q(
            u2, c2,
            "Arnold Gesell is best known for which theory of child development?",
            "அர்னால்ட் கெசல் எந்தக் குழந்தை வளர்ச்சிக் கோட்பாட்டிற்காக நன்கு அறியப்படுகிறார்?",
            "Maturation Theory", "முதிர்ச்சி கோட்பாடு (Maturation Theory)",
            [
                ("Psychoanalytic Theory", "உளப்பகுப்பாய்வு கோட்பாடு"),
                ("Social Learning Theory", "சமூகக் கற்றல் கோட்பாடு"),
                ("Operant Conditioning Theory", "செயல்படு ஆக்கநிலையிறுத்தக் கோட்பாடு"),
            ],
            "Arnold Gesell proposed Maturation Theory, arguing that motor and behavioural milestones unfold according to an innate biological timetable.",
            "அர்னால்ட் கெசலின் முதிர்ச்சி கோட்பாடு, குழந்தையின் உடல் மற்றும் நடத்தை வளர்ச்சி உள்ளார்ந்த உயிரியல் கால அட்டவணைப்படி நிகழ்கிறது எனக் கூறுகிறது.",
        ),
        _q(
            u2, c2,
            "Identical twins (Monozygotic twins) develop from:",
            "ஒத்த இரட்டையர்கள் (Monozygotic twins) எதிலிருந்து உருவாகிறார்கள்?",
            "A single fertilized ovum that splits into two", "இரண்டாகப் பிரிந்த ஒரே கருவுற்ற முட்டையிலிருந்து",
            [
                ("Two separate ova fertilized by two sperms", "இரு விந்தணுக்களால் கருவுற்ற இரு தனி முட்டைகளிலிருந்து"),
                ("Two ova fertilized by a single sperm", "ஒரே விந்தணுவால் கருவுற்ற இரு முட்டைகளிலிருந்து"),
                ("Environmental similarity during pregnancy", "கர்ப்பகால சூழல் ஒற்றுமையிலிருந்து"),
            ],
            "Monozygotic (identical) twins originate from one zygote splitting into two, so they share 100% of their genes and are always of the same sex.",
            "ஒத்த இரட்டையர்கள் ஒரே கருமுட்டை இரண்டாகப் பிரிவதால் உருவாகிறார்கள்; எனவே இவர்கள் 100% ஒரே மரபணுக்களைப் பகிர்ந்து எப்போதும் ஒரே பாலினத்தவராக இருப்பர்.",
        ),
        _q(
            u2, c2,
            "Early childhood (2 to 6 years) is frequently called the 'Toy Age' and also the:",
            "முற்காலக் குழந்தைப் பருவம் (2 முதல் 6 வயது) 'விளையாட்டுப் பொருள் பருவம்' (Toy Age) என்றும் வேறு எவ்வாறு அழைக்கப்படுகிறது?",
            "Questioning Age / Pre-gang Age", "கேள்வி கேட்கும் பருவம் / முன்கூட்டாளிப் பருவம்",
            [
                ("Gang Age", "கூட்டாளிப் பருவம்"),
                ("Storm and Stress Age", "புயலும் போராட்டமும் நிறைந்த பருவம்"),
                ("Age of Identity Crisis", "அடையாள நெருக்கடிப் பருவம்"),
            ],
            "Children aged 2–6 display intense curiosity ('Why?' questions) and play alongside peers before forming organized gangs, hence Questioning Age / Pre-gang Age.",
            "2 முதல் 6 வயதுக் குழந்தைகள் அதிக ஆர்வத்துடன் கேள்விகள் கேட்பதாலும், ஒழுங்கமைக்கப்பட்ட குழுக்களுக்கு முந்தைய நிலையில் இருப்பதாலும் இப்பெயர் பெற்றது.",
        ),
        _q(
            u2, c2,
            "Which endocrine gland is known as the 'Master Gland' because it regulates growth hormone and other endocrine glands?",
            "வளர்ச்சி ஹார்மோனையும் பிற நாளமில்லாச் சுரப்பிகளையும் கட்டுப்படுத்துவதால் 'தலைமைச் சுரப்பி' (Master Gland) என அழைக்கப்படும் சுரப்பி எது?",
            "Pituitary Gland", "பிட்யூட்டரி சுரப்பி",
            [
                ("Thyroid Gland", "தைராய்டு சுரப்பி"),
                ("Adrenal Gland", "அட்ரீனல் சுரப்பி"),
                ("Pancreas", "கணையம்"),
            ],
            "The pituitary gland at the base of the brain secretes growth hormone (somatotropin) and trophic hormones that regulate thyroid, adrenal, and gonadal glands.",
            "மூளையின் அடிப்பகுதியில் உள்ள பிட்யூட்டரி சுரப்பி வளர்ச்சி ஹார்மோனைச் சுரப்பதுடன் பிற நாளமில்லாச் சுரப்பிகளையும் கட்டுப்படுத்துகிறது.",
        ),
        _q(
            u2, c2,
            "Which principle explains why development does not occur in a straight line but moves forward, pauses to consolidate, and then advances again?",
            "வளர்ச்சி நேர்க்கோட்டில் நிகழாமல் முன்னேறி, நிலைப்படுத்திக்கொண்டு மீண்டும் முன்னேறும் தன்மையை விளக்கும் விதி எது?",
            "Principle of Spiral versus Linear Advancement", "சுருள் வடிவ வளர்ச்சி விதி (Spiral Advancement)",
            [
                ("Principle of Uniform Pattern", "சீரான மாதிரி விதி"),
                ("Principle of Interrelation", "இடைத்தொடர்பு விதி"),
                ("Principle of Predictability", "முன்கணிப்பு விதி"),
            ],
            "Development follows a spiral rather than a linear path: after a spurt of growth, the child consolidates gains before advancing to the next level.",
            "வளர்ச்சி நேர்க்கோடாக இல்லாமல் சுருள் வடிவில் நிகழ்கிறது; ஒவ்வொரு முன்னேற்றத்திற்குப் பிறகும் குழந்தை பெற்ற திறன்களை நிலைப்படுத்திக் கொள்கிறது.",
        ),
        _q(
            u2, c2,
            "The sudden rapid increase in height and weight occurring at the onset of adolescence is called the:",
            "குமரப்பருவத்தின் தொடக்கத்தில் உயரம் மற்றும் எடையில் ஏற்படும் திடீர் விரைவான அதிகரிப்பு எவ்வாறு அழைக்கப்படுகிறது?",
            "Adolescent Growth Spurt", "குமரப்பருவ வளர்ச்சிப் பாய்ச்சல் (Growth Spurt)",
            [
                ("Maturational Plateau", "முதிர்ச்சிச் சமதளம்"),
                ("Cephalocaudal Shift", "தலை-கால் மாற்றம்"),
                ("Cognitive Equilibration", "அறிவுசார் சமநிலை"),
            ],
            "Puberty triggers the adolescent growth spurt—typically starting around age 10–11 in girls and 12–13 in boys.",
            "பூப்படைதலுடன் தொடங்கும் இந்த விரைவான உடல் வளர்ச்சிப் பாய்ச்சல் பெண்களில் 10-11 வயதிலும் ஆண்களில் 12-13 வயதிலும் தொடங்குகிறது.",
        ),
        _q(
            u2, c2,
            "According to the principle of 'Individual Differences' in development, a teacher should:",
            "வளர்ச்சியில் 'தனியாள் வேற்றுமை' (Individual Differences) கோட்பாட்டின்படி ஒரு ஆசிரியர் என்ன செய்ய வேண்டும்?",
            "Adapt instructional methods and pace to suit diverse learners", "பல்வேறு மாணவர்களின் தேவைகளுக்கு ஏற்ப கற்பித்தல் முறைகளையும் வேகத்தையும் மாற்றியமைக்க வேண்டும்",
            [
                ("Expect every child of the same age to achieve identical mastery simultaneously", "ஒரே வயதுடைய அனைத்துக் குழந்தைகளும் ஒரே நேரத்தில் ஒரே திறனைப் பெற வேண்டும் என எதிர்பார்க்க வேண்டும்"),
                ("Use a single rigid lecture method for the entire class", "வகுப்பு முழுமைக்கும் ஒரே மாதிரியான விரிவுரை முறையைப் பயன்படுத்த வேண்டும்"),
                ("Compare slow learners publicly with top scorers", "மெதுவாகக் கற்போரை முதல் மதிப்பெண் பெறுவோருடன் பொதுவில் ஒப்பிட வேண்டும்"),
            ],
            "Because children vary widely in rate of maturation, aptitude, and background, differentiated instruction is essential in classrooms.",
            "குழந்தைகளிடையே வளர்ச்சி வேகம், நாட்டம் மற்றும் பின்னணியில் வேறுபாடுகள் உள்ளதால், மாணவர்களின் தேவைக்கேற்ப வேறுபடுத்தப்பட்ட கற்பித்தல் அவசியம்.",
        ),
    ])

    # =========================================================================
    # UNIT III: COGNITIVE DEVELOPMENT
    # =========================================================================
    u3 = "Unit III"
    c3 = "Unit III: Cognitive Development"

    items.extend([
        _q(
            u3, c3,
            "In Jean Piaget's theory, the process of modifying an existing schema or creating a new one to fit new information is called:",
            "ஜீன் பியாஜேயின் கோட்பாட்டில், புதிய தகவலுக்கு ஏற்ப ஏற்கனவே உள்ள மனத்திட்டத்தை (Schema) மாற்றியமைக்கும் அல்லது புதிதாக உருவாக்கும் செயல்முறை:",
            "Accommodation", "இணக்கமாக்கல் (Accommodation)",
            [
                ("Assimilation", "தன்வயமாக்கல் (Assimilation)"),
                ("Conservation", "மாறாத் தன்மை (Conservation)"),
                ("Centration", "மையப்படுத்தல் (Centration)"),
            ],
            "Assimilation fits new experiences into existing schemas, whereas Accommodation alters existing schemas or creates new ones when new data do not fit.",
            "புதிய அனுபவத்தை பழைய மனத்திட்டத்தில் சேர்ப்பது தன்வயமாக்கல்; புதிய தகவலுக்காக மனத்திட்டத்தை மாற்றியமைப்பது இணக்கமாக்கல் ஆகும்.",
        ),
        _q(
            u3, c3,
            "A child who calls a zebra a 'striped horse' because she already knows what a horse is demonstrates Piaget's concept of:",
            "குதிரையை ஏற்கனவே அறிந்த ஒரு குழந்தை வரிக்குதிரையைப் பார்த்து 'வரிக் குதிரை' என அழைப்பது பியாஜேயின் எந்தக் கருத்திற்கு எடுத்துக்காட்டு?",
            "Assimilation", "தன்வயமாக்கல் (Assimilation)",
            [
                ("Accommodation", "இணக்கமாக்கல் (Accommodation)"),
                ("Object Permanence", "பொருள் நிலைத்தன்மை"),
                ("Animism", "உயிரேற்றம் (Animism)"),
            ],
            "The child is incorporating the new animal (zebra) into her pre-existing 'horse' schema without creating a new category—a classic example of assimilation.",
            "குழந்தை வரிக்குதிரையைத் தன் ஏற்கனவே உள்ள 'குதிரை' என்ற மனத்திட்டத்தில் பொருத்திப் பார்ப்பதால் இது தன்வயமாக்கல் ஆகும்.",
        ),
        _q(
            u3, c3,
            "'Object Permanence'—understanding that an object continues to exist even when hidden from view—develops during which Piagetian stage?",
            "'பொருள் நிலைத்தன்மை' (Object Permanence)—ஒரு பொருள் பார்வையிலிருந்து மறைந்தாலும் அது தொடர்ந்து இருக்கும் என்ற புரிதல்—பியாஜேயின் எந்தப் பருவத்தில் வளர்கிறது?",
            "Sensorimotor Stage (0 to 2 years)", "புலன்-இயக்கப் பருவம் (0 முதல் 2 வயது)",
            [
                ("Pre-operational Stage (2 to 7 years)", "செயலுக்கு முற்பட்ட பருவம் (2 முதல் 7 வயது)"),
                ("Concrete Operational Stage (7 to 11 years)", "கண்கூடாகச் சிந்திக்கும் பருவம் (7 முதல் 11 வயது)"),
                ("Formal Operational Stage (11+ years)", "கருத்தியல் சிந்தனைப் பருவம் (11+ வயது)"),
            ],
            "Object permanence is the hallmark cognitive milestone of the Sensorimotor stage, typically emerging around 8–12 months of age.",
            "பொருள் நிலைத்தன்மை புலன்-இயக்கப் பருவத்தின் முக்கிய அறிவுசார் மைல்கல் ஆகும்; இது பொதுவாக 8 முதல் 12 மாதங்களில் தோன்றும்.",
        ),
        _q(
            u3, c3,
            "When a 4-year-old says 'The sun is sleeping behind the clouds because it is tired', the child is exhibiting:",
            "4 வயதுக் குழந்தை 'சூரியன் சோர்வாக இருப்பதால் மேகங்களுக்குப் பின்னால் தூங்குகிறது' என்று கூறுவது எதைக் குறிக்கிறது?",
            "Animism", "உயிரேற்றம் (Animism)",
            [
                ("Reversibility", "மீள்தன்மை"),
                ("Seriation", "வரிசைப்படுத்தல்"),
                ("Hypothetical-Deductive Reasoning", "கருதுகோள்-பகுப்பாய்வு சிந்தனை"),
            ],
            "Animism—attributing life, feelings, and intentions to inanimate objects—is a characteristic of Piaget's Pre-operational stage.",
            "உயிரற்ற பொருட்களுக்கு உயிரும் உணர்ச்சியும் இருப்பதாகக் கருதும் உயிரேற்றம் (Animism) செயலுக்கு முற்பட்ட பருவத்தின் பண்பாகும்.",
        ),
        _q(
            u3, c3,
            "In Lev Vygotsky's socio-cultural theory, the gap between what a learner can do independently and what they can achieve with guidance is the:",
            "லெவ் வைகாட்ஸ்கியின் சமூக-பண்பாட்டுக் கோட்பாட்டில், ஒரு மாணவர் தனியாகச் செய்யக்கூடியதற்கும் வழிகாட்டுதலுடன் செய்யக்கூடியதற்கும் இடையிலான இடைவெளி:",
            "Zone of Proximal Development (ZPD)", "அண்மை வளர்ச்சி மண்டலம் (ZPD)",
            [
                ("Schema of Equilibration", "சமநிலை மனத்திட்டம்"),
                ("Spiral Curriculum", "சுருள் பாடத்திட்டம்"),
                ("Discovery Learning Zone", "கண்டறிதல் கற்றல் மண்டலம்"),
            ],
            "Vygotsky defined the Zone of Proximal Development (ZPD) as the distance between actual developmental level and potential developmental level under adult/peer guidance.",
            "தனித்துச் செயல்படும் நிலைக்கும் தகுதியானவரின் உதவியுடன் செயல்படும் நிலைக்கும் இடைப்பட்ட பகுதியே அண்மை வளர்ச்சி மண்டலம் (ZPD) என வைகாட்ஸ்கி வரையறுத்தார்.",
        ),
        _q(
            u3, c3,
            "Temporary structured support given by a teacher or peer that is gradually withdrawn as the student gains competence is known as:",
            "மாணவர் திறமை பெறும் வரை ஆசிரியர் அல்லது சக மாணவர் வழங்கிப் பின்னர் படிப்படியாக விலக்கிக்கொள்ளும் தற்காலிக உதவி எவ்வாறு அழைக்கப்படுகிறது?",
            "Scaffolding", "சாரம் அமைத்தல் (Scaffolding)",
            [
                ("Conditioning", "ஆக்கநிலையிறுத்தம்"),
                ("Centration", "மையப்படுத்தல்"),
                ("Chunking", "தொகுத்தல்"),
            ],
            "Scaffolding (coined by Wood, Bruner & Ross based on Vygotsky's ideas) provides tailored hints, prompts, and cues within the ZPD until the learner works independently.",
            "சாரம் அமைத்தல் (Scaffolding) என்பது மாணவர் சுயமாகச் செயல்படும் வரை தேவைக்கேற்ப குறிப்புகள் மற்றும் உதவிகள் வழங்கிப் படிப்படியாகக் குறைக்கும் முறையாகும்.",
        ),
        _q(
            u3, c3,
            "What are the three modes of cognitive representation proposed by Jerome Bruner in correct developmental order?",
            "ஜெரோம் புரூனர் முன்வைத்த அறிவுசார் பிரதிநிதித்துவத்தின் மூன்று நிலைகளின் சரியான வரிசை எது?",
            "Enactive -> Iconic -> Symbolic", "செயல்நிலை -> உருவநிலை -> குறியீட்டு நிலை",
            [
                ("Symbolic -> Iconic -> Enactive", "குறியீட்டு நிலை -> உருவநிலை -> செயல்நிலை"),
                ("Iconic -> Enactive -> Symbolic", "உருவநிலை -> செயல்நிலை -> குறியீட்டு நிலை"),
                ("Sensorimotor -> Concrete -> Formal", "புலன்-இயக்க -> கண்கூடான -> கருத்தியல்"),
            ],
            "Bruner proposed that learners represent knowledge first through physical actions (Enactive), then visual images (Iconic), and finally language/symbols (Symbolic).",
            "புரூனரின் கோட்பாட்டின்படி அறிவு முதலில் செயல்நிலை (Enactive), பின்னர் உருவநிலை (Iconic), இறுதியில் குறியீட்டு நிலை (Symbolic) வழியாகப் பிரதிநிதித்துவப்படுத்தப்படுகிறது.",
        ),
        _q(
            u3, c3,
            "Which instrument is used in psychological laboratories to measure the 'Span of Attention'?",
            "உளவியல் ஆய்வகங்களில் 'கவன வீச்சு' (Span of Attention) அளவிடப் பயன்படும் கருவி எது?",
            "Tachistoscope", "டாக்கிஸ்டோஸ்கோப் (Tachistoscope)",
            [
                ("Ergograph", "எர்கோகிராஃப்"),
                ("Sphygmomanometer", "ஸ்பிக்மோமானோமீட்டர்"),
                ("Audiometer", "ஆடியோமீட்டர்"),
            ],
            "A Tachistoscope flashes visual stimuli (dots, letters, numbers) for a fraction of a second (e.g., 1/10 sec) to measure how many items a person can perceive in one glance.",
            "டாக்கிஸ்டோஸ்கோப் ஒரு வினாடியின் மிகச் சிறிய பகுதிக்குள் காட்சித் தூண்டல்களைக் காட்டி ஒருவரின் கவன வீச்சை அளவிட உதவுகிறது.",
        ),
        _q(
            u3, c3,
            "Mistaking a coiled rope in dim light for a snake is a classic example of:",
            "மங்கலான வெளிச்சத்தில் சுருண்டு கிடக்கும் கயிற்றைப் பாம்பு எனத் தவறாக உணர்வது எதற்குச் சிறந்த எடுத்துக்காட்டு?",
            "Illusion", "திரிபுக்காட்சி (Illusion)",
            [
                ("Hallucination", "இல்பொருள் காட்சி (Hallucination)"),
                ("Delusion", "மருட்சி (Delusion)"),
                ("Perceptual Constancy", "புலன்காட்சி நிலைத்தன்மை"),
            ],
            "An illusion is a misinterpretation of an actual external sensory stimulus (the rope), whereas a hallucination occurs in the complete absence of an external stimulus.",
            "உண்மையில் உள்ள புறத்தூண்டலை (கயிறு) தவறாகப் புரிந்துகொள்வது திரிபுக்காட்சி; புறத்தூண்டலே இல்லாமல் உணர்வது இல்பொருள் காட்சி ஆகும்.",
        ),
        _q(
            u3, c3,
            "According to George Miller (1956), the average capacity of human Short-Term Memory (STM) is:",
            "ஜார்ஜ் மில்லரின் (1956) கூற்றுப்படி, மனிதனின் குறுகிய கால நினைவின் (STM) சராசரி கொள்ளளவு எவ்வளவு?",
            "7 ± 2 items (chunks)", "7 ± 2 அலகுகள் (தொகுதிகள்)",
            [
                ("2 ± 1 items", "2 ± 1 அலகுகள்"),
                ("15 ± 3 items", "15 ± 3 அலகுகள்"),
                ("Unlimited items", "வரம்பற்ற அலகுகள்"),
            ],
            "George Miller's famous paper 'The Magical Number Seven, Plus or Minus Two' showed STM holds about 5 to 9 chunks of information.",
            "ஜார்ஜ் மில்லரின் ஆய்வின்படி குறுகிய கால நினைவு சராசரியாக 5 முதல் 9 தகவல் தொகுதிகளை (7 ± 2) தக்கவைத்துக் கொள்ளும்.",
        ),
        _q(
            u3, c3,
            "Who conducted pioneering experimental studies on memory and plotted the famous 'Curve of Forgetting'?",
            "நினைவாற்றல் குறித்து முன்னோடிப் பரிசோதனைகளை நடத்திப் புகழ்பெற்ற 'மறதி வளைகோட்டை' (Curve of Forgetting) வரைந்தவர் யார்?",
            "Hermann Ebbinghaus", "ஹெர்மன் எப்பிங்காஸ்",
            [
                ("Frederic Bartlett", "ஃபிரடெரிக் பார்ட்லெட்"),
                ("Ivan Pavlov", "இவான் பாவ்லோவ்"),
                ("Kurt Koffka", "கர்ட் கோஃப்கா"),
            ],
            "Hermann Ebbinghaus used nonsense syllables on himself and demonstrated that forgetting is most rapid immediately after learning and then levels off.",
            "ஹெர்மன் எப்பிங்காஸ் பொருளில்லா அசைகளைப் பயன்படுத்தி, கற்ற உடனேயே மறதி மிக வேகமாக நிகழ்ந்து பின்னர் குறைகிறது என்பதை மறதி வளைகோட்டின் மூலம் நிறுவினார்.",
        ),
        _q(
            u3, c3,
            "When newly learned Spanish vocabulary interferes with recalling previously learned French vocabulary, it is called:",
            "புதிதாகக் கற்ற ஸ்பானிஷ் சொற்கள் முன்பு கற்ற பிரெஞ்சு சொற்களை நினைவுகூருவதில் குறுக்கிடுவது எவ்வாறு அழைக்கப்படுகிறது?",
            "Retroactive Inhibition (Interference)", "பின்னோக்குத் தடை (Retroactive Inhibition)",
            [
                ("Proactive Inhibition (Interference)", "முன்னோக்குத் தடை (Proactive Inhibition)"),
                ("Repression", "அடக்குதல்"),
                ("Zeigarnik Effect", "ஜெய்கார்னிக் விளைவு"),
            ],
            "Retroactive inhibition occurs when new learning disrupts recall of old learning; proactive inhibition is when old learning disrupts new learning.",
            "புதிய கற்றல் பழைய கற்றலை மறக்கச் செய்தால் அது பின்னோக்குத் தடை; பழைய கற்றல் புதிய கற்றலைத் தடுத்தால் அது முன்னோக்குத் தடை ஆகும்.",
        ),
        _q(
            u3, c3,
            "The tendency to remember unfinished or interrupted tasks better than completed tasks is called the:",
            "முடிக்கப்பட்ட பணிகளை விட முடிக்கப்படாத அல்லது இடைமறிக்கப்பட்ட பணிகள் நன்கு நினைவில் இருக்கும் போக்கு எவ்வாறு அழைக்கப்படுகிறது?",
            "Zeigarnik Effect", "ஜெய்கார்னிக் விளைவு (Zeigarnik Effect)",
            [
                ("Halo Effect", "ஒளிவட்ட விளைவு"),
                ("Hawthorne Effect", "ஹாதோர்ன் விளைவு"),
                ("Pygmalion Effect", "பிக்மேலியன் விளைவு"),
            ],
            "Bluma Zeigarnik discovered that uncompleted tasks create cognitive tension that keeps them more accessible in memory than completed tasks.",
            "புளூமா ஜெய்கார்னிக் கண்டறிந்தபடி, முடிக்கப்படாத பணிகள் மன இறுக்கத்தை உருவாக்குவதால் அவை முடிக்கப்பட்ட பணிகளை விட எளிதில் நினைவில் இருக்கும்.",
        ),
        _q(
            u3, c3,
            "Which Gestalt law of perceptual organization explains why we perceive an incomplete circle with small gaps as a complete circle?",
            "சிறிய இடைவெளிகள் கொண்ட முழுமையற்ற வட்டத்தை நாம் முழு வட்டமாகவே உணருவதை விளக்கும் கெஸ்டால்ட் புலன்காட்சி விதி எது?",
            "Law of Closure", "மூடல் விதி (Law of Closure)",
            [
                ("Law of Proximity", "அண்மை விதி (Law of Proximity)"),
                ("Law of Similarity", "ஒப்புமை விதி (Law of Similarity)"),
                ("Law of Contrast", "வேற்றுமை விதி"),
            ],
            "The Law of Closure states that our brain naturally fills in missing gaps to perceive a complete, unified figure.",
            "மூடல் விதியின்படி, நம் மூளை விடுபட்ட இடைவெளிகளைத் தானாக நிரப்பி ஒரு முழுமையான வடிவமாகப் புலன்காட்சி செய்கிறது.",
        ),
        _q(
            u3, c3,
            "According to J.P. Guilford, thinking that explores many possible creative solutions to an open-ended problem is called:",
            "ஜே.பி. கில்ஃபோர்டின் கூற்றுப்படி, திறந்தநிலைப் பிரச்சினைக்குப் பல சாத்தியமான புதிய தீர்வுகளை ஆராயும் சிந்தனை எவ்வாறு அழைக்கப்படுகிறது?",
            "Divergent Thinking", "விரிசிந்தனை (Divergent Thinking)",
            [
                ("Convergent Thinking", "குவிசிந்தனை (Convergent Thinking)"),
                ("Autistic Thinking", "தற்செயல் சிந்தனை"),
                ("Perceptual Thinking", "புலன்காட்சிச் சிந்தனை"),
            ],
            "Divergent thinking generates multiple varied, original ideas and is the core cognitive driver of creativity; convergent thinking narrows down to one correct answer.",
            "விரிசிந்தனை பல புதிய, மாறுபட்ட தீர்வுகளை உருவாக்குகிறது மற்றும் படைப்பாற்றலின் அடித்தளமாகும்; குவிசிந்தனை ஒரே சரியான விடையை நோக்கிச் செல்லும்.",
        ),
    ])

    # =========================================================================
    # UNIT IV: SOCIAL, EMOTIONAL AND MORAL DEVELOPMENT
    # =========================================================================
    u4 = "Unit IV"
    c4 = "Unit IV: Social, Emotional and Moral Development"

    items.extend([
        _q(
            u4, c4,
            "How many psychosocial stages of human development did Erik Erikson propose across the lifespan?",
            "எரிக் எரிக்சன் மனித வாழ்நாள் முழுமைக்கும் எத்தனை உள-சமூக வளர்ச்சி நிலைகளை (Psychosocial Stages) முன்வைத்தார்?",
            "8 stages", "8 நிலைகள்",
            [
                ("4 stages", "4 நிலைகள்"),
                ("5 stages", "5 நிலைகள்"),
                ("6 stages", "6 நிலைகள்"),
            ],
            "Erik Erikson proposed 8 psychosocial stages spanning from infancy (Trust vs. Mistrust) to late adulthood (Integrity vs. Despair).",
            "எரிக் எரிக்சன் குழவிப் பருவம் (நம்பிக்கை எதிர் அவநம்பிக்கை) முதல் முதுமைப் பருவம் (முழுமை எதிர் விரக்தி) வரை 8 உள-சமூக நிலைகளை முன்வைத்தார்.",
        ),
        _q(
            u4, c4,
            "Lawrence Kohlberg's theory of moral development consists of:",
            "லாரன்ஸ் கோல்பர்க்கின் ஒழுக்க வளர்ச்சிக் கோட்பாடு எத்தனை நிலைகள் மற்றும் படிநிலைகளைக் கொண்டது?",
            "3 levels and 6 stages", "3 மட்டங்கள் மற்றும் 6 படிநிலைகள்",
            [
                ("2 levels and 4 stages", "2 மட்டங்கள் மற்றும் 4 படிநிலைகள்"),
                ("4 levels and 8 stages", "4 மட்டங்கள் மற்றும் 8 படிநிலைகள்"),
                ("3 levels and 9 stages", "3 மட்டங்கள் மற்றும் 9 படிநிலைகள்"),
            ],
            "Kohlberg organized moral development into 3 levels (Pre-conventional, Conventional, Post-conventional), each containing 2 stages (6 stages total).",
            "கோல்பர்க் ஒழுக்க வளர்ச்சியை 3 மட்டங்களாகவும் (மரபுக்கு முற்பட்ட, மரபுசார், மரபுக்கு அப்பாற்பட்ட), ஒவ்வொரு மட்டத்திற்கும் 2 வீதம் மொத்தம் 6 படிநிலைகளாகவும் பிரித்தார்.",
        ),
        _q(
            u4, c4,
            "Who critiqued Kohlberg's moral development theory for male gender bias and proposed an 'Ethics of Care'?",
            "கோல்பர்க்கின் ஒழுக்க வளர்ச்சிக் கோட்பாட்டில் ஆண் சார்பு இருப்பதாக விமர்சித்து 'அக்கறை நெறிமுறை' (Ethics of Care) என்ற கருத்தை முன்வைத்தவர் யார்?",
            "Carol Gilligan", "கரோல் கில்லிகன்",
            [
                ("Mary Ainsworth", "மேரி எயின்ஸ்வொர்த்"),
                ("Melanie Klein", "மெலனி கிளெயின்"),
                ("Karen Horney", "கரேன் ஹார்னி"),
            ],
            "Carol Gilligan argued in 'In a Different Voice' (1982) that women's moral reasoning often emphasizes interpersonal care and responsibility rather than abstract justice alone.",
            "கரோல் கில்லிகன், பெண்களின் ஒழுக்கச் சிந்தனை வெறும் நீதி விதிகளை விட மனித உறவுகள் மற்றும் அக்கறையை மையமாகக் கொண்டது என வாதிட்டார்.",
        ),
        _q(
            u4, c4,
            "Who popularized the concept of Emotional Intelligence (EQ) through his 1995 bestselling book 'Emotional Intelligence'?",
            "1995-இல் வெளிவந்த 'Emotional Intelligence' என்ற நூலின் மூலம் மனவெழுச்சி நுண்ணறிவு (EQ) என்ற கருத்தைப் பிரபலப்படுத்தியவர் யார்?",
            "Daniel Goleman", "டேனியல் கோல்மன்",
            [
                ("Howard Gardner", "ஹோவர்ட் கார்ட்னர்"),
                ("Robert Sternberg", "ராபர்ட் ஸ்டெர்ன்பெர்க்"),
                ("Raymond Cattell", "ரேமண்ட் கேட்டல்"),
            ],
            "While Peter Salovey and John Mayer originally coined the term 'Emotional Intelligence' (1990), Daniel Goleman popularized it globally in 1995.",
            "பீட்டர் சாலோவி மற்றும் ஜான் மேயர் இச்சொல்லை உருவாக்கினாலும், டேனியல் கோல்மன் 1995-இல் எழுதிய நூலின் மூலம் இதைப் பிரபலப்படுத்தினார்.",
        ),
        _q(
            u4, c4,
            "Which of the following is NOT one of Daniel Goleman's five core components of Emotional Intelligence?",
            "பின்வருவனவற்றில் டேனியல் கோல்மனின் மனவெழுச்சி நுண்ணறிவின் ஐந்து முக்கியக் கூறுகளில் இடம்பெறாதது எது?",
            "Abstract Mathematical Reasoning", "நுண்ணிய கணிதப் பகுத்தறிவு",
            [
                ("Self-Awareness", "தன்னுணர்வு (Self-Awareness)"),
                ("Empathy", "பிறர் உணர்வு அறிதல் (Empathy)"),
                ("Self-Regulation", "தன்னைக் கட்டுப்படுத்தல் (Self-Regulation)"),
            ],
            "Goleman's 5 components of EQ are Self-Awareness, Self-Regulation, Motivation, Empathy, and Social Skills.",
            "கோல்மனின் மனவெழுச்சி நுண்ணறிவின் 5 கூறுகள்: தன்னுணர்வு, தன்னைக் கட்டுப்படுத்தல், ஊக்கம், பிறர் உணர்வு அறிதல் மற்றும் சமூகத் திறன்கள்.",
        ),
        _q(
            u4, c4,
            "According to William McDougall, every basic human instinct is associated with a corresponding:",
            "வில்லியம் மெக்டூகலின் கூற்றுப்படி, ஒவ்வொரு அடிப்படை மனித இயல்பூக்கமும் (Instinct) எதனுடன் தொடர்புடையது?",
            "Primary Emotion", "அடிப்படை மனவெழுச்சி (Primary Emotion)",
            [
                ("IQ Score", "நுண்ணறிவு ஈவு"),
                ("Moral Stage", "ஒழுக்க நிலை"),
                ("Conditioned Reflex", "ஆக்கநிலையிறுத்தப்பட்ட அனிச்சை"),
            ],
            "McDougall identified 14 instincts, each paired with an emotion—for example, Escape with Fear, Combat with Anger, and Curiosity with Wonder.",
            "மெக்டூகல் 14 இயல்பூக்கங்களையும் அவற்றுடன் இணைந்த மனவெழுச்சிகளையும் குறிப்பிட்டார் (எ.கா: தப்பித்தல்-பயம், போரிடுதல்-கோபம், ஆர்வம்-வியப்பு).",
        ),
        _q(
            u4, c4,
            "In McDougall's list of instincts and emotions, the instinct of 'Escape' (Flight) corresponds to the emotion of:",
            "மெக்டூகலின் இயல்பூக்க-மனவெழுச்சிப் பட்டியலில் 'தப்பித்தல்' (Escape) என்ற இயல்பூக்கத்துடன் தொடர்புடைய மனவெழுச்சி எது?",
            "Fear", "பயம் (Fear)",
            [
                ("Anger", "கோபம்"),
                ("Wonder", "வியப்பு"),
                ("Disgust", "வெறுப்பு"),
            ],
            "In McDougall's theory, the instinct of Escape/Flight is accompanied by the emotion of Fear.",
            "மெக்டூகலின் கோட்பாட்டின்படி தப்பித்தல் என்ற இயல்பூக்கத்துடன் பயம் என்ற மனவெழுச்சி இணைந்துள்ளது.",
        ),
        _q(
            u4, c4,
            "Who developed the 'Attachment Theory' emphasizing the critical bond between an infant and primary caregiver?",
            "குழந்தைக்கும் முதன்மைப் பராமரிப்பாளருக்கும் இடையிலான பிணைப்பின் முக்கியத்துவத்தை வலியுறுத்தும் 'பிணைப்புக் கோட்பாட்டை' (Attachment Theory) உருவாக்கியவர் யார்?",
            "John Bowlby", "ஜான் பவுல்பி",
            [
                ("Urie Bronfenbrenner", "யூரி பிரான்ஃபென்பிரென்னர்"),
                ("Lawrence Kohlberg", "லாரன்ஸ் கோல்பர்க்"),
                ("William McDougall", "வில்லியம் மெக்டூகல்"),
            ],
            "John Bowlby formulated Attachment Theory, and Mary Ainsworth later expanded it empirically using the 'Strange Situation' procedure.",
            "ஜான் பவுல்பி பிணைப்புக் கோட்பாட்டை உருவாக்கினார்; பின்னர் மேரி எயின்ஸ்வொர்த் 'Strange Situation' ஆய்வின் மூலம் இதை விரிவுபடுத்தினார்.",
        ),
        _q(
            u4, c4,
            "According to the James-Lange Theory of Emotion, what is the sequence of an emotional experience?",
            "ஜேம்ஸ்-லாங்கே மனவெழுச்சிக் கோட்பாட்டின்படி, ஒரு மனவெழுச்சி அனுபவத்தின் வரிசை என்ன?",
            "Stimulus -> Physiological Arousal -> Emotion", "தூண்டல் -> உடலியல் மாற்றம் -> மனவெழுச்சி",
            [
                ("Stimulus -> Emotion -> Physiological Arousal", "தூண்டல் -> மனவெழுச்சி -> உடலியல் மாற்றம்"),
                ("Stimulus -> Simultaneous Emotion and Arousal", "தூண்டல் -> மனவெழுச்சியும் உடலியல் மாற்றமும் ஒரே நேரத்தில்"),
                ("Emotion -> Stimulus -> Cognitive Appraisal", "மனவெழுச்சி -> தூண்டல் -> அறிவுசார் மதிப்பீடு"),
            ],
            "James-Lange proposed that we feel afraid because we tremble and run (physiological reaction precedes conscious emotion), whereas Cannon-Bard argued they occur simultaneously.",
            "ஜேம்ஸ்-லாங்கே கோட்பாட்டின்படி நாம் நடுங்கி ஓடுவதாலேயே பயம் உணர்கிறோம் (உடலியல் மாற்றம் முதலில் நிகழும்); கேனன்-பார்ட் கோட்பாடு இரண்டும் ஒரே நேரத்தில் நிகழும் என்கிறது.",
        ),
        _q(
            u4, c4,
            "Who proposed the Ecological Systems Theory explaining child development through nested environmental layers?",
            "குழந்தை வளர்ச்சியை ஒன்றோடொன்று இணைந்த சூழலியல் அடுக்குகள் மூலம் விளக்கும் 'சூழலியல் அமைப்புக் கோட்பாட்டை' (Ecological Systems Theory) முன்வைத்தவர் யார்?",
            "Urie Bronfenbrenner", "யூரி பிரான்ஃபென்பிரென்னர்",
            [
                ("Lev Vygotsky", "லெவ் வைகாட்ஸ்கி"),
                ("Erik Erikson", "எரிக் எரிக்சன்"),
                ("Albert Bandura", "ஆல்பர்ட் பண்டுரா"),
            ],
            "Urie Bronfenbrenner identified five nested systems: Microsystem, Mesosystem, Exosystem, Macrosystem, and Chronosystem.",
            "யூரி பிரான்ஃபென்பிரென்னர் நுண்மண்டலம், இடைமண்டலம், புறமண்டலம், பெருமண்டலம் மற்றும் காலமண்டலம் என ஐந்து சூழலியல் அடுக்குகளை முன்வைத்தார்.",
        ),
        _q(
            u4, c4,
            "According to Jean Piaget, young children (ages 5–9) who view rules as fixed, unchangeable, and handed down by authority are in the stage of:",
            "ஜீன் பியாஜேயின் கூற்றுப்படி, விதிகள் மாற்ற முடியாதவை மற்றும் பெரியவர்களால் வழங்கப்பட்டவை எனக் கருதும் 5-9 வயதுக் குழந்தைகள் எந்த ஒழுக்க நிலையில் உள்ளனர்?",
            "Heteronomous Morality (Moral Realism)", "பிறர்சார் ஒழுக்க நிலை (Heteronomous Morality)",
            [
                ("Autonomous Morality (Moral Relativism)", "தன்னாட்சி ஒழுக்க நிலை (Autonomous Morality)"),
                ("Post-conventional Morality", "மரபுக்கு அப்பாற்பட்ட ஒழுக்க நிலை"),
                ("Social Contract Orientation", "சமூக ஒப்பந்த நிலை"),
            ],
            "Piaget distinguished Heteronomous Morality (rules are rigid, judged by consequences) from Autonomous Morality (rules are mutually agreed, judged by intentions).",
            "பியாஜே ஒழுக்க வளர்ச்சியைப் பிறர்சார் ஒழுக்க நிலை (விதிகள் மாறாதவை) மற்றும் தன்னாட்சி ஒழுக்க நிலை (விதிகள் பரஸ்பர ஒப்பந்தம்) எனப் பிரித்தார்.",
        ),
        _q(
            u4, c4,
            "According to K.M.B. Bridges, what is the only undifferentiated emotion present in a newborn infant at birth?",
            "கே.எம்.பி. பிரிட்ஜஸின் (Bridges) கூற்றுப்படி, பிறந்த குழந்தையிடம் காணப்படும் ஒரே பிரித்தறியப்படாத மனவெழுச்சி எது?",
            "General Excitement", "பொதுவான கிளர்ச்சி (General Excitement)",
            [
                ("Jealousy", "பொறாமை"),
                ("Affection", "அன்பு"),
                ("Fear", "பயம்"),
            ],
            "Bridges found that newborns show only general excitement, which differentiates into distress and delight by 3 months, and later into fear, anger, joy, and affection.",
            "பிரிட்ஜஸின் ஆய்வின்படி பிறந்த குழந்தையிடம் பொதுவான கிளர்ச்சி மட்டுமே காணப்படும்; இது 3 மாதங்களில் துன்பம் மற்றும் மகிழ்ச்சியாகப் பிரிகிறது.",
        ),
        _q(
            u4, c4,
            "The word 'Emotion' is derived from the Latin word 'Emovere', which means:",
            "'Emotion' (மனவெழுச்சி) என்ற சொல் 'Emovere' என்ற இலத்தீன் சொல்லிலிருந்து பெறப்பட்டது; இதன் பொருள்:",
            "To stir up or excite", "கிளர்ந்தெழச் செய்தல் / தூண்டுதல்",
            [
                ("To calm down", "அமைதிப்படுத்துதல்"),
                ("To memorize", "மனப்பாடம் செய்தல்"),
                ("To reason logically", "தர்க்கரீதியாகச் சிந்தித்தல்"),
            ],
            "Emovere means to stir up, agitate, or excite—reflecting the aroused physiological and psychological state during an emotion.",
            "இலத்தீன் சொல்லான 'Emovere' என்பதற்குக் கிளர்ந்தெழச் செய்தல் அல்லது தூண்டுதல் என்று பொருள்.",
        ),
    ])

    # =========================================================================
    # UNIT V: LEARNING
    # =========================================================================
    u5 = "Unit V"
    c5 = "Unit V: Learning"

    items.extend([
        _q(
            u5, c5,
            "In Ivan Pavlov's Classical Conditioning experiment with dogs, the ringing bell AFTER conditioning became the:",
            "இவான் பாவ்லோவின் நாய் மீதான ஆக்கநிலையிறுத்தப் பரிசோதனையில், பயிற்சிக்குப் பிறகு மணியோசை எவ்வாறு மாறியது?",
            "Conditioned Stimulus (CS)", "ஆக்கநிலையிறுத்தப்பட்ட தூண்டல் (CS)",
            [
                ("Unconditioned Stimulus (UCS)", "இயற்கையான தூண்டல் (UCS)"),
                ("Unconditioned Response (UCR)", "இயற்கையான துலங்கல் (UCR)"),
                ("Neutral Response (NR)", "நடுநிலைத் துலங்கல் (NR)"),
            ],
            "Before conditioning, the bell is a Neutral Stimulus. After repeated pairing with food (UCS), the bell alone elicits salivation (CR) and becomes the Conditioned Stimulus (CS).",
            "பயிற்சிக்கு முன் மணியோசை நடுநிலைத் தூண்டலாக இருந்தது; உணவுடன் தொடர்ந்து இணைக்கப்பட்ட பிறகு அது ஆக்கநிலையிறுத்தப்பட்ட தூண்டலாக (CS) மாறியது.",
        ),
        _q(
            u5, c5,
            "In Classical Conditioning, when the conditioned stimulus (bell) is repeatedly presented without food and the conditioned response (salivation) gradually disappears, it is called:",
            "ஆக்கநிலையிறுத்தத்தில் உணவு இல்லாமல் மணியோசை மட்டும் தொடர்ந்து ஒலிக்கப்படும்போது உமிழ்நீர் சுரப்பு படிப்படியாக மறைவது எவ்வாறு அழைக்கப்படுகிறது?",
            "Extinction", "அழிதல் (Extinction)",
            [
                ("Spontaneous Recovery", "தன்னிச்சையான மீட்சி"),
                ("Stimulus Generalization", "தூண்டல் பொதுமைப்படுத்தல்"),
                ("Higher-Order Conditioning", "உயர்நிலை ஆக்கநிலையிறுத்தம்"),
            ],
            "Extinction is the gradual weakening and disappearance of a conditioned response when the conditioned stimulus is no longer reinforced with the unconditioned stimulus.",
            "இயற்கைத் தூண்டல் (உணவு) இல்லாமல் ஆக்கநிலையிறுத்தப்பட்ட தூண்டல் மட்டும் மீண்டும் மீண்டும் வழங்கப்படும்போது துலங்கல் மறைவது அழிதல் (Extinction) ஆகும்.",
        ),
        _q(
            u5, c5,
            "Who formulated the 'Trial and Error' theory of learning using a hungry cat in a puzzle box?",
            "பசியுள்ள பூனையைப் புதிர்ப் பெட்டியில் வைத்து 'முயன்று தவறிக் கற்றல்' (Trial and Error) கோட்பாட்டை உருவாக்கியவர் யார்?",
            "E.L. Thorndike", "இ.எல். தார்ண்டைக்",
            [
                ("B.F. Skinner", "பி.எஃப். ஸ்கின்னர்"),
                ("Wolfgang Kohler", "உல்ஃப்கேங் கோலர்"),
                ("Edward Tolman", "எட்வர்ட் டோல்மன்"),
            ],
            "Edward Lee Thorndike placed a hungry cat inside a puzzle box and showed that learning occurs through gradual elimination of wrong responses and stamping in of correct ones.",
            "தார்ண்டைக் பசியுள்ள பூனையைப் புதிர்ப் பெட்டியில் வைத்துத் தவறான முயற்சிகள் குறைந்து சரியான துலங்கல் நிலைபெறுவதன் மூலம் கற்றல் நிகழ்கிறது என்பதை நிறுவினார்.",
        ),
        _q(
            u5, c5,
            "Which of Thorndike's three primary laws of learning states that responses followed by satisfying consequences are strengthened?",
            "மகிழ்ச்சியளிக்கும் விளைவுகளைத் தொடர்ந்து வரும் துலங்கல்கள் வலுப்பெறும் எனக் கூறும் தார்ண்டைக்கின் முதன்மைக் கற்றல் விதி எது?",
            "Law of Effect", "விளைவு விதி (Law of Effect)",
            [
                ("Law of Readiness", "ஆயத்த விதி (Law of Readiness)"),
                ("Law of Exercise", "பயிற்சி விதி (Law of Exercise)"),
                ("Law of Primacy", "முதன்மை விதி"),
            ],
            "Thorndike's Law of Effect states that connections followed by a satisfying state of affairs are strengthened, while those followed by an annoying state are weakened.",
            "தார்ண்டைக்கின் விளைவு விதியின்படி, திருப்தியான விளைவைத் தரும் செயல் வலுப்பெற்று மீண்டும் செய்யப்படும்; அதிருப்தி தரும் செயல் பலவீனமடையும்.",
        ),
        _q(
            u5, c5,
            "B.F. Skinner's Operant Conditioning is directly applied in education through:",
            "பி.எஃப். ஸ்கின்னரின் செயல்படு ஆக்கநிலையிறுத்தம் கல்வியில் நேரடியாக எதன் மூலம் பயன்படுத்தப்படுகிறது?",
            "Programmed Learning (Linear Programming)", "திட்டமிட்ட கற்றல் (Programmed Learning)",
            [
                ("Discovery Learning", "கண்டறிதல் கற்றல்"),
                ("Advance Organizers", "முன்னேற்பாட்டு அமைப்பாளர்கள்"),
                ("Brainstorming Sessions", "மூளைச்சலவை அமர்வுகள்"),
            ],
            "Skinner developed Linear Programmed Instruction and teaching machines, breaking content into small frames with immediate reinforcement.",
            "ஸ்கின்னர் பாடப்பொருளைச் சிறிய படிகளாகப் பிரித்து உடனடி வலுவூட்டல் வழங்கும் திட்டமிட்ட கற்றல் (Programmed Learning) மற்றும் கற்பித்தல் இயந்திரங்களை உருவாக்கினார்.",
        ),
        _q(
            u5, c5,
            "Wolfgang Kohler demonstrated 'Insight Learning' through his famous experiments with:",
            "உல்ஃப்கேங் கோலர் 'உட்காட்சி வழி கற்றல்' (Insight Learning) கோட்பாட்டை எந்த விலங்கின் மீதான பரிசோதனைகள் மூலம் நிறுவினார்?",
            "Chimpanzees (Sultan)", "சிம்பன்சி குரங்குகள் (சுல்தான்)",
            [
                ("White Rats", "வெள்ளை எலிகள்"),
                ("Pigeons", "புறாக்கள்"),
                ("Dogs", "நாய்கள்"),
            ],
            "Kohler observed a chimpanzee named Sultan suddenly stacking boxes or joining two sticks together to reach hanging bananas—illustrating holistic insight ('Aha!' experience).",
            "கோலர் 'சுல்தான்' என்ற சிம்பன்சி பெட்டிகளை அடுக்கியும் குச்சிகளை இணைத்தும் வாழைப்பழத்தை எடுத்ததைக் கொண்டு உட்காட்சி வழி கற்றலை நிறுவினார்.",
        ),
        _q(
            u5, c5,
            "Albert Bandura's Social Learning (Observational Learning) theory was famously demonstrated using the:",
            "ஆல்பர்ட் பண்டுராவின் சமூகக் கற்றல் (உற்றுநோக்கிக் கற்றல்) கோட்பாடு எந்தப் புகழ்பெற்ற பரிசோதனையின் மூலம் நிறுவப்பட்டது?",
            "Bobo Doll Experiment", "போபோ பொம்மைப் பரிசோதனை (Bobo Doll Experiment)",
            [
                ("Puzzle Box Experiment", "புதிர்ப் பெட்டிப் பரிசோதனை"),
                ("Little Albert Experiment", "லிட்டில் ஆல்பர்ட் பரிசோதனை"),
                ("Skinner Box Experiment", "ஸ்கின்னர் பெட்டிப் பரிசோதனை"),
            ],
            "In Bandura's Bobo doll experiment (1961), children imitated aggressive behaviours they observed adults performing on an inflatable doll.",
            "1961-இல் நடத்தப்பட்ட போபோ பொம்மைப் பரிசோதனையில், பெரியவர்களின் வன்முறை நடத்தையைப் பார்த்த குழந்தைகள் அதையே பின்பற்றிச் செய்ததை பண்டுரா நிறுவினார்.",
        ),
        _q(
            u5, c5,
            "What are the four sequential processes involved in Bandura's Observational Learning?",
            "பண்டுராவின் உற்றுநோக்கிக் கற்றலில் உள்ள நான்கு வரிசைமுறைச் செயல்பாடுகள் எவை?",
            "Attention -> Retention -> Reproduction -> Motivation", "கவனம் -> இருத்தி வைத்தல் -> மீளுருவாக்கம் -> ஊக்கம்",
            [
                ("Motivation -> Attention -> Extinction -> Retention", "ஊக்கம் -> கவனம் -> அழிதல் -> இருத்தி வைத்தல்"),
                ("Stimulus -> Response -> Reinforcement -> Insight", "தூண்டல் -> துலங்கல் -> வலுவூட்டல் -> உட்காட்சி"),
                ("Preparation -> Incubation -> Illumination -> Verification", "ஆயத்தம் -> அடைகாத்தல் -> ஒளிர்வு -> சரிபார்த்தல்"),
            ],
            "Bandura specified four steps for observational learning: attending to the model, retaining the mental image, motor reproduction, and motivation to perform.",
            "உற்றுநோக்கிக் கற்றலின் நான்கு படிகள்: கவனம் செலுத்துதல், நினைவில் இருத்தி வைத்தல், செய்து காட்டுதல் (மீளுருவாக்கம்) மற்றும் ஊக்கம்.",
        ),
        _q(
            u5, c5,
            "Who introduced the concept of 'Advance Organizer' to promote Meaningful Verbal Learning?",
            "பொருளுணர்ந்து கற்றலை (Meaningful Verbal Learning) ஊக்குவிக்க 'முன்னேற்பாட்டு அமைப்பாளர்' (Advance Organizer) என்ற கருத்தை அறிமுகப்படுத்தியவர் யார்?",
            "David Ausubel", "டேவிட் ஆசுபெல்",
            [
                ("Jerome Bruner", "ஜெரோம் புரூனர்"),
                ("Robert Gagne", "ராபர்ட் காக்னே"),
                ("Carl Rogers", "கார்ல் ரோஜர்ஸ்"),
            ],
            "David Ausubel proposed Meaningful Reception Learning, where Advance Organizers bridge prior cognitive structure with new instructional material.",
            "டேவிட் ஆசுபெல் பழைய அறிவுடன் புதிய பாடப்பொருளை இணைக்கும் 'முன்னேற்பாட்டு அமைப்பாளர்' (Advance Organizer) கருத்தை அறிமுகப்படுத்தினார்.",
        ),
        _q(
            u5, c5,
            "Edward Tolman's experiments with rats in a maze led to the concepts of 'Cognitive Map' and:",
            "புதிர் வழித்தடத்தில் எலிகளை வைத்து எட்வர்ட் டோல்மன் நடத்திய பரிசோதனைகள் 'அறிவுசார் வரைபடம்' (Cognitive Map) மற்றும் எந்தக் கருத்திற்கு வழிவகுத்தன?",
            "Latent Learning", "மறைமுகக் கற்றல் (Latent Learning)",
            [
                ("Insight Learning", "உட்காட்சி வழி கற்றல்"),
                ("Classical Conditioning", "தொன்மை ஆக்கநிலையிறுத்தம்"),
                ("Trial and Error Learning", "முயன்று தவறிக் கற்றல்"),
            ],
            "Tolman showed that rats formed a mental Cognitive Map of the maze even without rewards, demonstrating Latent Learning once food was introduced.",
            "டோல்மன் வெகுமதி இல்லாமலேயே எலிகள் வழித்தடத்தின் மன வரைபடத்தை உருவாக்கிக்கொண்டு, உணவு வைத்தவுடன் வெளிப்படுத்தியதை மறைமுகக் கற்றல் என்றார்.",
        ),
        _q(
            u5, c5,
            "When prior knowledge of riding a bicycle helps a person learn to ride a motorcycle more easily, it is an example of:",
            "மிதிவண்டி ஓட்டத் தெரிந்த முன் அனுபவம் இருசக்கர மோட்டார் வாகனம் ஓட்டக் கற்றுக்கொள்வதற்கு உதவுவது எதற்கு எடுத்துக்காட்டு?",
            "Positive Transfer of Learning", "நேர்மறைக் கற்றல் மாற்றம் (Positive Transfer)",
            [
                ("Negative Transfer of Learning", "எதிர்மறைக் கற்றல் மாற்றம்"),
                ("Zero Transfer of Learning", "பூஜ்யக் கற்றல் மாற்றம்"),
                ("Bilateral Transfer of Learning", "இருபக்கக் கற்றல் மாற்றம்"),
            ],
            "Positive transfer occurs when learning in one situation facilitates or accelerates learning in another situation.",
            "ஒரு சூழலில் பெற்ற கற்றல் மற்றொரு சூழலில் கற்பதை எளிதாக்கினால் அது நேர்மறைக் கற்றல் மாற்றம் எனப்படும்.",
        ),
        _q(
            u5, c5,
            "A driver accustomed to left-hand drive cars in the USA struggles initially when driving a right-hand drive car in India. This illustrates:",
            "அமெரிக்காவில் இடதுபக்க ஓட்டுநர் இருக்கை கொண்ட கார்களை ஓட்டிப் பழகியவர் இந்தியாவில் வலதுபக்க கார்களை ஓட்டும்போது தொடக்கத்தில் சிரமப்படுவது எதைக் குறிக்கிறது?",
            "Negative Transfer of Learning", "எதிர்மறைக் கற்றல் மாற்றம் (Negative Transfer)",
            [
                ("Positive Transfer of Learning", "நேர்மறைக் கற்றல் மாற்றம்"),
                ("Zero Transfer of Learning", "பூஜ்யக் கற்றல் மாற்றம்"),
                ("Vertical Transfer of Learning", "செங்குத்துக் கற்றல் மாற்றம்"),
            ],
            "Negative transfer occurs when previously learned habits interfere with or hinder performance in a new task.",
            "முன்பு கற்ற பழக்கவழக்கங்கள் புதிய செயலைக் கற்பதில் தடையாக அமைந்தால் அது எதிர்மறைக் கற்றல் மாற்றம் ஆகும்.",
        ),
        _q(
            u5, c5,
            "Training the right hand to write or draw leading to improved skill in the untrained left hand is called:",
            "வலது கைக்கு அளிக்கப்படும் பயிற்சி பயிற்சியளிக்கப்படாத இடது கையின் திறனையும் மேம்படுத்துவது எவ்வாறு அழைக்கப்படுகிறது?",
            "Bilateral Transfer of Learning", "இருபக்கக் கற்றல் மாற்றம் (Bilateral Transfer)",
            [
                ("Zero Transfer of Learning", "பூஜ்யக் கற்றல் மாற்றம்"),
                ("Negative Transfer of Learning", "எதிர்மறைக் கற்றல் மாற்றம்"),
                ("Sequential Transfer", "தொடர் மாற்றம்"),
            ],
            "Bilateral (cross-education) transfer occurs when training one limb transfers to the opposite symmetric limb of the body.",
            "உடலின் ஒரு பக்க உறுப்புக்கு அளிக்கப்படும் பயிற்சி எதிர்ப்பக்க உறுப்பிற்கும் பரவுவது இருபக்கக் கற்றல் மாற்றம் ஆகும்.",
        ),
        _q(
            u5, c5,
            "In a Learning Curve, a flat horizontal period during which practice continues but no apparent progress is seen is called a:",
            "கற்றல் வளைகோட்டில், பயிற்சி தொடர்ந்தாலும் முன்னேற்றம் ஏதும் தெரியாமல் கிடைமட்டமாகக் காணப்படும் பகுதி எவ்வாறு அழைக்கப்படுகிறது?",
            "Learning Plateau", "கற்றல் சமதளம் (Learning Plateau)",
            [
                ("Learning Spurt", "கற்றல் பாய்ச்சல்"),
                ("Physiological Limit", "உடலியல் வரம்பு"),
                ("Extinction Curve", "அழிதல் வளைகோடு"),
            ],
            "A learning plateau is a temporary flat phase in a learning curve caused by fatigue, poor methods, or boredom; it can be overcome by changing strategies or boosting motivation.",
            "களைப்பு, தவறான பயிற்சி முறை அல்லது சலிப்பு காரணமாக முன்னேற்றம் தற்காலிகமாகத் தேங்கும் நிலை கற்றல் சமதளம் எனப்படும்.",
        ),
        _q(
            u5, c5,
            "According to Robert Gagne's 'Nine Events of Instruction', what is the very first instructional event a teacher should perform?",
            "ராபர்ட் காக்னேயின் 'ஒன்பது கற்பித்தல் நிகழ்வுகளின்படி' (Nine Events of Instruction), ஒரு ஆசிரியர் முதலில் செய்ய வேண்டிய நிகழ்வு எது?",
            "Gaining Attention", "கவனத்தை ஈர்த்தல் (Gaining Attention)",
            [
                ("Assessing Performance", "செயல்திறனை மதிப்பிடுதல்"),
                ("Providing Feedback", "பின்னூட்டம் வழங்குதல்"),
                ("Enhancing Retention and Transfer", "நினைவையும் மாற்றத்தையும் மேம்படுத்துதல்"),
            ],
            "Gagne's 9 events begin with (1) Gaining attention, followed by (2) Informing learners of objectives, (3) Stimulating recall of prior learning, etc.",
            "காக்னேயின் ஒன்பது கற்பித்தல் நிகழ்வுகளில் முதலாவது மாணவர்களின் கவனத்தை ஈர்த்தல்; இரண்டாவது கற்றல் நோக்கங்களைத் தெரிவித்தல் ஆகும்.",
        ),
    ])

    return items


def _handcrafted_units_6_to_10() -> list[dict]:
    items = []

    # =========================================================================
    # UNIT VI: INTELLIGENCE AND CREATIVITY
    # =========================================================================
    u6 = "Unit VI"
    c6 = "Unit VI: Intelligence and Creativity"

    items.extend([
        _q(
            u6, c6,
            "Who developed the first practical intelligence test in Paris in 1905 to identify schoolchildren needing special academic assistance?",
            "1905-இல் பாரிஸில் சிறப்புக் கல்வி உதவி தேவைப்படும் பள்ளி மாணவர்களைக் கண்டறிய முதல் நடைமுறை நுண்ணறிவுச் சோதனையை உருவாக்கியவர்கள் யார்?",
            "Alfred Binet and Theodore Simon", "ஆல்ஃபிரட் பினே மற்றும் தியோடர் சைமன்",
            [
                ("Lewis Terman and David Wechsler", "லூயிஸ் டெர்மன் மற்றும் டேவிட் வெக்ஸ்லர்"),
                ("Charles Spearman and L.L. Thurstone", "சார்லஸ் ஸ்பியர்மேன் மற்றும் எல்.எல். தர்ஸ்டோன்"),
                ("J.P. Guilford and Howard Gardner", "ஜே.பி. கில்ஃபோர்ட் மற்றும் ஹோவர்ட் கார்ட்னர்"),
            ],
            "Alfred Binet and Theodore Simon constructed the 1905 Binet-Simon Scale and introduced the concept of Mental Age (MA).",
            "ஆல்ஃபிரட் பினே மற்றும் தியோடர் சைமன் 1905-இல் முதல் நுண்ணறிவு அளவுகோலை உருவாக்கி 'மனவயது' (Mental Age) என்ற கருத்தை அறிமுகப்படுத்தினர்.",
        ),
        _q(
            u6, c6,
            "The standard formula for Intelligence Quotient, IQ = (Mental Age / Chronological Age) × 100, was finalized by:",
            "நுண்ணறிவு ஈவுக்கான சூத்திரம் IQ = (மனவயது / காலவயது) × 100 என்பதை முழுமைப்படுத்திப் பிரபலப்படுத்தியவர் யார்?",
            "Lewis Terman (multiplying William Stern's ratio by 100)", "லூயிஸ் டெர்மன் (வில்லியம் ஸ்டெர்னின் விகிதத்தை 100-ஆல் பெருக்கி)",
            [
                ("Alfred Binet", "ஆல்ஃபிரட் பினே"),
                ("Charles Spearman", "சார்லஸ் ஸ்பியர்மேன்"),
                ("Francis Galton", "ஃபிரான்சிஸ் கால்டன்"),
            ],
            "William Stern proposed the Mental Quotient (MA/CA) in 1912, and Lewis Terman multiplied it by 100 in the 1916 Stanford-Binet revision to remove decimals.",
            "வில்லியம் ஸ்டெர்ன் 1912-இல் மனவயது/காலவயது விகிதத்தை முன்வைத்தார்; லூயிஸ் டெர்மன் 1916 ஸ்டான்ஃபோர்ட்-பினே சோதனையில் அதை 100-ஆல் பெருக்கி IQ சூத்திரமாக்கினார்.",
        ),
        _q(
            u6, c6,
            "In Charles Spearman's Two-Factor Theory of Intelligence, the 'g' factor represents:",
            "சார்லஸ் ஸ்பியர்மேனின் இரு-காரணி நுண்ணறிவுக் கோட்பாட்டில் 'g' காரணி எதைக் குறிக்கிறது?",
            "General mental energy common to all intellectual tasks", "அனைத்து அறிவுசார் செயல்களுக்கும் பொதுவான மன ஆற்றல்",
            [
                ("Specific acquired skill in a single domain", "ஒரு குறிப்பிட்ட துறையில் மட்டும் பெற்ற சிறப்புத் திறன்"),
                ("Genetic height and physical strength", "மரபணு உயரம் மற்றும் உடல் வலிமை"),
                ("Group factor shared only by mathematical tests", "கணிதச் சோதனைகளில் மட்டும் பகிரப்படும் குழுக் காரணி"),
            ],
            "Spearman proposed that every intellectual performance involves a General factor ('g', innate universal mental ability) and a Specific factor ('s', task-specific ability).",
            "ஸ்பியர்மேனின் கோட்பாட்டின்படி 'g' காரணி என்பது அனைத்து அறிவுசார் பணிகளிலும் பயன்படும் பொதுவான மன ஆற்றல்; 's' காரணி குறிப்பிட்ட செயலுக்குரிய சிறப்புத் திறன் ஆகும்.",
        ),
        _q(
            u6, c6,
            "L.L. Thurstone's Group Factor Theory proposed how many Primary Mental Abilities (PMA)?",
            "எல்.எல். தர்ஸ்டோனின் குழுக் காரணிக் கோட்பாடு எத்தனை முதன்மை மனத்திறன்களை (Primary Mental Abilities) முன்வைத்தது?",
            "7 Primary Mental Abilities", "7 முதன்மை மனத்திறன்கள்",
            [
                ("2 Primary Mental Abilities", "2 முதன்மை மனத்திறன்கள்"),
                ("5 Primary Mental Abilities", "5 முதன்மை மனத்திறன்கள்"),
                ("12 Primary Mental Abilities", "12 முதன்மை மனத்திறன்கள்"),
            ],
            "Thurstone identified 7 Primary Mental Abilities: Verbal Comprehension, Word Fluency, Number Facility, Spatial Visualization, Associative Memory, Perceptual Speed, and Reasoning.",
            "தர்ஸ்டோன் 7 முதன்மை மனத்திறன்களைக் கண்டறிந்தார்: சொற்பொருள் புரிதல், சொல் சரளம், எண் திறன், இடவெளித் திறன், நினைவு, புலன்காட்சி வேகம் மற்றும் பகுத்தறிவு.",
        ),
        _q(
            u6, c6,
            "In J.P. Guilford's Structure of Intellect (SOI) three-dimensional model, intelligence is classified along which three dimensions?",
            "ஜே.பி. கில்ஃபோர்டின் முப்பரிமாண அறிவுக் கட்டமைப்பு மாதிரியில் (SOI) நுண்ணறிவு எந்த மூன்று பரிமாணங்களில் வகைப்படுத்தப்படுகிறது?",
            "Operations, Contents, and Products", "செயல்பாடுகள், உள்ளடக்கங்கள் மற்றும் விளைவுகள்",
            [
                ("Analytical, Creative, and Practical", "பகுப்பாய்வு, படைப்பாற்றல் மற்றும் நடைமுறை"),
                ("Fluid, Crystallized, and Emotional", "திரவ, படிக மற்றும் மனவெழுச்சி"),
                ("General, Specific, and Social", "பொது, சிறப்பு மற்றும் சமூக"),
            ],
            "Guilford's SOI cube originally had 5 Operations × 4 Contents × 6 Products = 120 cells (later expanded to 150 and 180 cells).",
            "கில்ஃபோர்டின் அறிவுக் கட்டமைப்பு மாதிரி செயல்பாடுகள் (Operations), உள்ளடக்கங்கள் (Contents), விளைவுகள் (Products) ஆகிய 3 பரிமாணங்களைக் கொண்டது (120/150/180 அலகுகள்).",
        ),
        _q(
            u6, c6,
            "According to Robert Sternberg's Triarchic Theory of Intelligence, the three components of intelligence are:",
            "ராபர்ட் ஸ்டெர்ன்பெர்க்கின் மும்மை நுண்ணறிவுக் கோட்பாட்டின்படி (Triarchic Theory) நுண்ணறிவின் மூன்று கூறுகள் எவை?",
            "Analytical (Componential), Creative (Experiential), and Practical (Contextual)", "பகுப்பாய்வு, படைப்பாற்றல் மற்றும் நடைமுறை (சூழல்சார்) நுண்ணறிவு",
            [
                ("Linguistic, Musical, and Spatial", "மொழி, இசை மற்றும் இடவெளி நுண்ணறிவு"),
                ("Fluid, Crystallized, and Mechanical", "திரவ, படிக மற்றும் இயந்திர நுண்ணறிவு"),
                ("Abstract, Concrete, and Social", "நுண், கண்கூடான மற்றும் சமூக நுண்ணறிவு"),
            ],
            "Sternberg's Triarchic Theory comprises Analytical (book smarts), Creative (novel problem-solving), and Practical (street smarts / adapting to environment) intelligence.",
            "ஸ்டெர்ன்பெர்க்கின் மும்மைக் கோட்பாடு பகுப்பாய்வு (Componential), படைப்பாற்றல் (Experiential) மற்றும் நடைமுறை (Contextual) நுண்ணறிவுகளை உள்ளடக்கியது.",
        ),
        _q(
            u6, c6,
            "Raymond Cattell distinguished between 'Fluid Intelligence (Gf)' and 'Crystallized Intelligence (Gc)'. Which statement is TRUE about Crystallized Intelligence?",
            "ரேமண்ட் கேட்டல் 'திரவ நுண்ணறிவு (Gf)' மற்றும் 'படிக நுண்ணறிவு (Gc)' ஆகியவற்றை வேறுபடுத்தினார். படிக நுண்ணறிவு குறித்த சரியான கூற்று எது?",
            "It reflects accumulated knowledge, vocabulary, and experience, and continues to grow with age", "இது கற்றல், சொற்களஞ்சியம் மற்றும் அனுபவத்தால் சேரும் அறிவைக் குறிக்கும்; வயதுடன் தொடர்ந்து வளரும்",
            [
                ("It is purely biological and declines sharply after age 20", "இது முற்றிலும் உயிரியல் சார்ந்தது; 20 வயதுக்குப் பிறகு வேகமாகக் குறையும்"),
                ("It is completely independent of schooling and culture", "இது பள்ளிக்கல்வி மற்றும் பண்பாட்டிலிருந்து முற்றிலும் சுயாதீனமானது"),
                ("It measures only physical reaction speed", "இது உடல் எதிர்வினை வேகத்தை மட்டுமே அளவிடுகிறது"),
            ],
            "Fluid intelligence (Gf) is innate reasoning in novel tasks (peaking in early adulthood), whereas Crystallized intelligence (Gc) is acquired knowledge and skills that increase over life.",
            "திரவ நுண்ணறிவு புதிய பிரச்சினைகளைத் தீர்க்கும் இயல்பான திறன்; படிக நுண்ணறிவு என்பது கல்வி மற்றும் அனுபவத்தால் வளரும் அறிவும் திறன்களும் ஆகும்.",
        ),
        _q(
            u6, c6,
            "Which intelligence test is a widely used non-verbal, culture-fair test suitable for individuals across different languages and backgrounds?",
            "வெவ்வேறு மொழி மற்றும் பண்பாட்டுப் பின்னணி கொண்டவர்களுக்குப் பொருத்தமான, சொற்களற்ற மற்றும் பண்பாட்டுச் சார்பற்ற (Culture-fair) நுண்ணறிவுச் சோதனை எது?",
            "Raven's Progressive Matrices", "ராவனின் முன்னேற்ற அணிகள் சோதனை (Raven's Progressive Matrices)",
            [
                ("Stanford-Binet Verbal Scale", "ஸ்டான்ஃபோர்ட்-பினே சொல் அளவுகோல்"),
                ("Army Alpha Test", "ஆர்மி ஆல்ஃபா சோதனை"),
                ("Word Association Test", "சொல் இணைப்புச் சோதனை"),
            ],
            "Raven's Progressive Matrices uses abstract geometric pattern-completion items requiring no reading or language proficiency, making it culture-fair.",
            "ராவனின் முன்னேற்ற அணிகள் சோதனை வடிவியல் அமைப்புகளை நிரப்பும் முறையில் அமைந்துள்ளதால் மொழி மற்றும் பண்பாட்டுச் சார்பற்ற சோதனையாகப் பயன்படுகிறது.",
        ),
        _q(
            u6, c6,
            "What is the correct sequence of Graham Wallas's (1926) four stages of the creative process?",
            "கிரஹாம் வாலஸ் (1926) முன்வைத்த படைப்பாற்றல் செயல்முறையின் நான்கு நிலைகளின் சரியான வரிசை எது?",
            "Preparation -> Incubation -> Illumination -> Verification", "ஆயத்தம் -> அடைகாத்தல் -> ஒளிர்வு -> சரிபார்த்தல்",
            [
                ("Incubation -> Preparation -> Verification -> Illumination", "அடைகாத்தல் -> ஆயத்தம் -> சரிபார்த்தல் -> ஒளிர்வு"),
                ("Illumination -> Preparation -> Incubation -> Verification", "ஒளிர்வு -> ஆயத்தம் -> அடைகாத்தல் -> சரிபார்த்தல்"),
                ("Preparation -> Verification -> Incubation -> Illumination", "ஆயத்தம் -> சரிபார்த்தல் -> அடைகாத்தல் -> ஒளிர்வு"),
            ],
            "Wallas's creative stages: Preparation (gathering info), Incubation (unconscious processing), Illumination (sudden 'Aha!' idea), and Verification (testing the idea).",
            "வாலஸின் படைப்பாற்றல் நிலைகள்: ஆயத்தம் (தகவல் சேகரிப்பு), அடைகாத்தல் (ஆழ்மனச் செயலாக்கம்), ஒளிர்வு (திடீர் தீர்வு தோன்றல்), சரிபார்த்தல் (சோதித்தல்).",
        ),
        _q(
            u6, c6,
            "In E. Paul Torrance's Tests of Creative Thinking (TTCT), which four dimensions are primarily evaluated?",
            "இ. பால் டோரன்ஸின் படைப்பாற்றல் சிந்தனைச் சோதனையில் (TTCT) முக்கியமாக அளவிடப்படும் நான்கு பரிமாணங்கள் எவை?",
            "Fluency, Flexibility, Originality, and Elaboration", "சரளம், நெகிழ்வுத்தன்மை, புதுமை (மூலத்தன்மை) மற்றும் விரிவாக்கம்",
            [
                ("Memory, Attention, Speed, and Accuracy", "நினைவு, கவனம், வேகம் மற்றும் துல்லியம்"),
                ("Validity, Reliability, Objectivity, and Norms", "ஏற்புடைமை, நம்பகத்தன்மை, புறநிலை மற்றும் நெறிமுறை"),
                ("Reading, Writing, Arithmetic, and Drawing", "வாசிப்பு, எழுத்து, கணிதம் மற்றும் ஓவியம்"),
            ],
            "Torrance's TTCT evaluates Fluency (number of ideas), Flexibility (variety of categories), Originality (uniqueness), and Elaboration (richness of detail).",
            "டோரன்ஸின் படைப்பாற்றல் சோதனை சரளம் (கருத்துகளின் எண்ணிக்கை), நெகிழ்வுத்தன்மை (பல்வகைமை), புதுமை மற்றும் விரிவாக்கம் ஆகிய 4 பரிமாணங்களை மதிப்பிடுகிறது.",
        ),
        _q(
            u6, c6,
            "Who introduced the 'Brainstorming' technique as a group method to foster creative thinking?",
            "குழுவாக இணைந்து படைப்பாற்றல் சிந்தனையைத் தூண்டும் 'மூளைச்சலவை' (Brainstorming) உத்தியை அறிமுகப்படுத்தியவர் யார்?",
            "Alex F. Osborn", "அலெக்ஸ் எஃப். ஆஸ்போர்ன்",
            [
                ("E. Paul Torrance", "இ. பால் டோரன்ஸ்"),
                ("Graham Wallas", "கிரஹாம் வாலஸ்"),
                ("J.P. Guilford", "ஜே.பி. கில்ஃபோர்ட்"),
            ],
            "Alex Osborn developed Brainstorming in the 1940s, emphasizing deferred judgment and generating a high quantity of free-flowing ideas.",
            "அலெக்ஸ் ஆஸ்போர்ன் மூளைச்சலவை உத்தியை உருவாக்கினார்; இதில் உடனடி விமர்சனத்தைத் தவிர்த்து அதிகப்படியான புதிய கருத்துகளைத் திரட்டுவது முக்கியம்.",
        ),
        _q(
            u6, c6,
            "David Wechsler's intelligence scale designed specifically for school-age children (6 to 16 years) is abbreviated as:",
            "6 முதல் 16 வயதுடைய பள்ளி மாணவர்களுக்காக டேவிட் வெக்ஸ்லர் வடிவமைத்த நுண்ணறிவு அளவுகோலின் சுருக்கம் எது?",
            "WISC (Wechsler Intelligence Scale for Children)", "WISC (குழந்தைகளுக்கான வெக்ஸ்லர் நுண்ணறிவு அளவுகோல்)",
            [
                ("WAIS (Wechsler Adult Intelligence Scale)", "WAIS (பெரியவர்களுக்கான வெக்ஸ்லர் அளவுகோல்)"),
                ("WPPSI (Wechsler Preschool and Primary Scale)", "WPPSI (முன்பருவக் குழந்தைகளுக்கான அளவுகோல்)"),
                ("MMPI (Minnesota Multiphasic Personality Inventory)", "MMPI (மினசோட்டா ஆளுமைப் பட்டியல்)"),
            ],
            "Wechsler created three age-specific scales: WPPSI (preschoolers), WISC (school children 6–16), and WAIS (adults 16+).",
            "வெக்ஸ்லர் மூன்று வயது அளவுகோல்களை உருவாக்கினார்: WPPSI (முன்பருவக் குழந்தைகள்), WISC (6-16 வயதுப் பள்ளி மாணவர்கள்), WAIS (பெரியவர்கள்).",
        ),
    ])

    # =========================================================================
    # UNIT VII: MOTIVATION AND GROUP DYNAMICS
    # =========================================================================
    u7 = "Unit VII"
    c7 = "Unit VII: Motivation and Group Dynamics"

    items.extend([
        _q(
            u7, c7,
            "In Abraham Maslow's Hierarchy of Needs, what is the correct bottom-to-top order of the five basic levels?",
            "ஆபிரகாம் மாஸ்லோவின் தேவைகளின் படிநிலையில் கீழிருந்து மேல் நோக்கிய ஐந்து அடிப்படை நிலைகளின் சரியான வரிசை எது?",
            "Physiological -> Safety -> Love & Belongingness -> Esteem -> Self-Actualization", "உடலியல் -> பாதுகாப்பு -> அன்பு மற்றும் சார்ந்திருத்தல் -> தன்மதிப்பு -> தன்னிறைவு",
            [
                ("Safety -> Physiological -> Esteem -> Love -> Self-Actualization", "பாதுகாப்பு -> உடலியல் -> தன்மதிப்பு -> அன்பு -> தன்னிறைவு"),
                ("Physiological -> Love -> Safety -> Self-Actualization -> Esteem", "உடலியல் -> அன்பு -> பாதுகாப்பு -> தன்னிறைவு -> தன்மதிப்பு"),
                ("Self-Actualization -> Esteem -> Love -> Safety -> Physiological", "தன்னிறைவு -> தன்மதிப்பு -> அன்பு -> பாதுகாப்பு -> உடலியல்"),
            ],
            "Maslow's pyramid progresses from lower-order deficiency needs (Physiological, Safety, Belongingness, Esteem) up to the growth need of Self-Actualization.",
            "மாஸ்லோவின் படிநிலை உடலியல் தேவைகளிலிருந்து தொடங்கி பாதுகாப்பு, அன்பு/சார்ந்திருத்தல், தன்மதிப்பு வழியாக உச்சத்தில் தன்னிறைவை (Self-Actualization) அடைகிறது.",
        ),
        _q(
            u7, c7,
            "According to Maslow, the highest level of need—realizing one's fullest personal potential—is called:",
            "மாஸ்லோவின் கூற்றுப்படி, ஒருவரின் முழுமையான திறனை உணர்ந்து வெளிப்படுத்தும் மிக உயர்ந்த தேவை நிலை எது?",
            "Self-Actualization", "தன்னிறைவு (Self-Actualization)",
            [
                ("Esteem Need", "தன்மதிப்புத் தேவை"),
                ("Safety Need", "பாதுகாப்புத் தேவை"),
                ("Affiliation Need", "இணைவுத் தேவை"),
            ],
            "Self-actualization sits at the apex of Maslow's hierarchy and represents the growth need to become everything one is capable of becoming.",
            "தன்னிறைவு என்பது மாஸ்லோவின் படிநிலையின் உச்சியில் உள்ள வளர்ச்சித் தேவையாகும்; இது ஒருவரின் உள்ளார்ந்த முழுத் திறனையும் அடைவதைக் குறிக்கும்.",
        ),
        _q(
            u7, c7,
            "Who developed the 'Achievement Motivation Theory' (n-Ach) emphasizing the drive to excel against standards of excellence?",
            "சிறந்து விளங்க வேண்டும் என்ற உந்துதலை வலியுறுத்தும் 'அடைவு ஊக்கக் கோட்பாட்டை' (Achievement Motivation Theory) உருவாக்கியவர் யார்?",
            "David McClelland", "டேவிட் மெக்லீலண்ட்",
            [
                ("Frederick Herzberg", "ஃபிரடெரிக் ஹெர்ஸ்பெர்க்"),
                ("Clark Hull", "கிளார்க் ஹல்"),
                ("Kurt Lewin", "கர்ட் லெவின்"),
            ],
            "David McClelland (along with John Atkinson) studied Need for Achievement (n-Ach), Need for Affiliation (n-Aff), and Need for Power (n-Pow).",
            "டேவிட் மெக்லீலண்ட் அடைவுத் தேவை (n-Ach), இணைவுத் தேவை (n-Aff) மற்றும் அதிகாரத் தேவை (n-Pow) ஆகியவற்றை உள்ளடக்கிய அடைவு ஊக்கக் கோட்பாட்டை உருவாக்கினார்.",
        ),
        _q(
            u7, c7,
            "A student reads science encyclopedias purely out of curiosity and joy of learning, without expecting grades or prizes. This is an example of:",
            "மதிப்பெண்களோ பரிசுகளோ எதிர்பார்க்காமல், கற்கும் ஆர்வத்தாலும் மகிழ்ச்சியாலும் மட்டுமே அறிவியல் கலைக்களஞ்சியங்களைப் படிக்கும் மாணவரின் ஊக்கம்:",
            "Intrinsic Motivation", "அக ஊக்கம் (Intrinsic Motivation)",
            [
                ("Extrinsic Motivation", "புற ஊக்கம் (Extrinsic Motivation)"),
                ("Negative Motivation", "எதிர்மறை ஊக்கம்"),
                ("Physiological Drive", "உடலியல் உந்துதல்"),
            ],
            "Intrinsic motivation arises from internal interest, enjoyment, and personal satisfaction in the activity itself rather than external rewards.",
            "வெளிப்புற வெகுமதிகளை எதிர்பார்க்காமல் செயலின் மீதான உள்ளார்ந்த ஆர்வமும் மகிழ்ச்சியும் தரும் உந்துதல் அக ஊக்கம் (Intrinsic Motivation) எனப்படும்.",
        ),
        _q(
            u7, c7,
            "In Frederick Herzberg's Two-Factor Theory, salary, working conditions, and company policies are classified as:",
            "ஃபிரடெரிக் ஹெர்ஸ்பெர்க்கின் இரு-காரணி ஊக்கக் கோட்பாட்டில் ஊதியம், பணிச்சூழல் மற்றும் நிறுவன விதிகள் எவ்வாறு வகைப்படுத்தப்படுகின்றன?",
            "Hygiene Factors", "சுகாதாரக் காரணிகள் (Hygiene Factors)",
            [
                ("Motivator Factors", "ஊக்கக் காரணிகள் (Motivators)"),
                ("Self-Actualization Factors", "தன்னிறைவுக் காரணிகள்"),
                ("Cognitive Factors", "அறிவுசார் காரணிகள்"),
            ],
            "In Herzberg's theory, Hygiene factors prevent dissatisfaction when adequate, whereas Motivators (achievement, recognition, responsibility) actively create satisfaction.",
            "ஹெர்ஸ்பெர்க்கின் கோட்பாட்டின்படி சுகாதாரக் காரணிகள் அதிருப்தியைத் தடுக்கும்; சாதனை, அங்கீகாரம், பொறுப்பு போன்றவை ஊக்கக் காரணிகளாகச் செயல்படும்.",
        ),
        _q(
            u7, c7,
            "The 'Sociometric Technique' (Sociogram) used to study interpersonal attraction, stars, and isolates in a classroom was introduced by:",
            "வகுப்பறையில் மாணவர்களிடையேயான நட்பு, நட்சத்திரங்கள் (Stars) மற்றும் தனிமைப்பட்டோரை (Isolates) ஆராயும் 'சமூக அளவியல்' (Sociometry) முறையை அறிமுகப்படுத்தியவர் யார்?",
            "J.L. Moreno", "ஜே.எல். மொரினோ",
            [
                ("Kurt Lewin", "கர்ட் லெவின்"),
                ("Bruce Tuckman", "புரூஸ் டக்மேன்"),
                ("Muzafer Sherif", "முசாஃபர் ஷெரீஃப்"),
            ],
            "Jacob L. Moreno developed Sociometry and the Sociogram to map social preferences, peer acceptance, cliques, and isolated students in a group.",
            "ஜே.எல். மொரினோ வகுப்பறைக் குழுவில் மாணவர்களின் சமூக உறவுகளையும் தனிமைப்பட்டவர்களையும் கண்டறிய சமூக அளவியல் மற்றும் சமூக வரைபடத்தை உருவாக்கினார்.",
        ),
        _q(
            u7, c7,
            "In a classroom Sociogram, a student who is chosen as a preferred partner by the largest number of classmates is called a:",
            "வகுப்பறை சமூக வரைபடத்தில் (Sociogram) பெரும்பாலான சக மாணவர்களால் விரும்பித் தேர்ந்தெடுக்கப்படும் மாணவர் எவ்வாறு அழைக்கப்படுகிறார்?",
            "Star", "நட்சத்திரம் (Star)",
            [
                ("Isolate", "தனிமைப்பட்டவர் (Isolate)"),
                ("Rejectee", "புறக்கணிக்கப்பட்டவர் (Rejectee)"),
                ("Clique", "சிறுகுழு (Clique)"),
            ],
            "In sociometry, a 'Star' receives the highest number of positive peer choices, whereas an 'Isolate' receives none.",
            "சமூக அளவியலில் அதிகபட்ச சக மாணவர்களின் விருப்பத் தேர்வைப் பெறுபவர் 'நட்சத்திரம்' (Star) என்றும் யாராலும் தேர்ந்தெடுக்கப்படாதவர் 'தனிமைப்பட்டவர்' (Isolate) என்றும் அழைக்கப்படுவர்.",
        ),
        _q(
            u7, c7,
            "Kurt Lewin, Lippitt, and White identified three classic leadership styles. Which style produced the highest group morale and sustained productivity?",
            "கர்ட் லெவின் மற்றும் குழுவினர் அடையாளம் கண்ட மூன்று தலைமைத்துவப் பாணிகளில் எது மிக உயர்ந்த குழு மனவுறுதியையும் நிலையான செயல்திறனையும் தந்தது?",
            "Democratic Leadership", "ஜனநாயகத் தலைமைத்துவம் (Democratic Leadership)",
            [
                ("Authoritarian (Autocratic) Leadership", "சர்வாதிகாரத் தலைமைத்துவம்"),
                ("Laissez-Faire Leadership", "தலையிடாத் தலைமைத்துவம் (Laissez-Faire)"),
                ("Bureaucratic Leadership", "அதிகாரத்துவத் தலைமைத்துவம்"),
            ],
            "Lewin's studies showed Democratic leadership fosters cooperation, creativity, and consistent performance even when the leader is absent.",
            "லெவினின் ஆய்வின்படி ஜனநாயகத் தலைமைத்துவம் ஒத்துழைப்பு, படைப்பாற்றல் மற்றும் தலைவர் இல்லாதபோதும் தொடர்ச்சியான செயல்திறனை உருவாக்கியது.",
        ),
        _q(
            u7, c7,
            "What is the correct sequence of Bruce Tuckman's five stages of group development?",
            "புரூஸ் டக்மேனின் குழு வளர்ச்சியின் ஐந்து நிலைகளின் சரியான வரிசை எது?",
            "Forming -> Storming -> Norming -> Performing -> Adjourning", "உருவாக்கம் -> மோதல் -> நெறிப்படுத்தல் -> செயல்படல் -> கலைதல்",
            [
                ("Storming -> Forming -> Performing -> Norming -> Adjourning", "மோதல் -> உருவாக்கம் -> செயல்படல் -> நெறிப்படுத்தல் -> கலைதல்"),
                ("Forming -> Norming -> Storming -> Performing -> Adjourning", "உருவாக்கம் -> நெறிப்படுத்தல் -> மோதல் -> செயல்படல் -> கலைதல்"),
                ("Performing -> Norming -> Storming -> Forming -> Adjourning", "செயல்படல் -> நெறிப்படுத்தல் -> மோதல் -> உருவாக்கம் -> கலைதல்"),
            ],
            "Tuckman's model traces group evolution through Forming, Storming, Norming, Performing, and (added later) Adjourning.",
            "டக்மேனின் குழு வளர்ச்சி மாதிரி உருவாக்கம் (Forming), மோதல் (Storming), நெறிப்படுத்தல் (Norming), செயல்படல் (Performing) மற்றும் கலைதல் (Adjourning) என்ற வரிசையில் அமையும்.",
        ),
        _q(
            u7, c7,
            "The standard sequence of the Motivational Cycle is:",
            "ஊக்கச் சுழற்சியின் (Motivational Cycle) சரியான வரிசை எது?",
            "Need -> Drive -> Arousal -> Goal-Directed Behaviour -> Achievement -> Reduction of Arousal", "தேவை -> உந்துதல் -> கிளர்ச்சி -> இலக்கு நோக்கிய நடத்தை -> அடைவு -> கிளர்ச்சித் தணிவு",
            [
                ("Achievement -> Need -> Drive -> Goal-Directed Behaviour", "அடைவு -> தேவை -> உந்துதல் -> இலக்கு நோக்கிய நடத்தை"),
                ("Drive -> Achievement -> Need -> Arousal", "உந்துதல் -> அடைவு -> தேவை -> கிளர்ச்சி"),
                ("Goal -> Need -> Extinction -> Drive", "இலக்கு -> தேவை -> அழிதல் -> உந்துதல்"),
            ],
            "A motivational cycle begins with a Need (deficit), which creates a Drive (tension), leading to Goal-directed behaviour, Goal achievement, and reduction of tension.",
            "ஊக்கச் சுழற்சி தேவையுடன் தொடங்கி உந்துதல், கிளர்ச்சி, இலக்கு நோக்கிய நடத்தை, இலக்கு அடைவு மற்றும் இறுதியில் கிளர்ச்சித் தணிவுடன் நிறைவடைகிறது.",
        ),
        _q(
            u7, c7,
            "According to the Yerkes-Dodson Law, the relationship between arousal (motivation) and task performance is best represented by:",
            "யெர்க்ஸ்-டாட்சன் விதியின்படி (Yerkes-Dodson Law), கிளர்ச்சி (ஊக்கம்) மற்றும் செயல்திறனுக்கு இடையிலான தொடர்பு எவ்வாறு இருக்கும்?",
            "An inverted U-shaped curve (moderate arousal yields optimal performance)", "தலைகீழ் U-வடிவ வளைகோடு (மிதமான கிளர்ச்சி சிறந்த செயல்திறனைத் தரும்)",
            [
                ("A strictly linear upward line", "நேர்க்கோட்டு உயர்வு"),
                ("A strictly downward line", "நேர்க்கோட்டு வீழ்ச்சி"),
                ("Zero correlation between arousal and performance", "இரண்டிற்கும் தொடர்பு இல்லை"),
            ],
            "The Yerkes-Dodson Law states that performance improves with arousal up to an optimal moderate level, beyond which excessive anxiety impairs performance.",
            "யெர்க்ஸ்-டாட்சன் விதிப்படி மிதமான கிளர்ச்சி மிகச்சிறந்த செயல்திறனைத் தரும்; மிகக் குறைந்த அல்லது மிக அதிக பதற்றம் செயல்திறனைக் குறைக்கும்.",
        ),
        _q(
            u7, c7,
            "Who coined the term 'Group Dynamics' and applied field theory to social groups?",
            "'குழு இயங்கியல்' (Group Dynamics) என்ற சொல்லை உருவாக்கி சமூகக் குழுக்களுக்குக் களக் கோட்பாட்டைப் பயன்படுத்தியவர் யார்?",
            "Kurt Lewin", "கர்ட் லெவின்",
            [
                ("J.L. Moreno", "ஜே.எல். மொரினோ"),
                ("Abraham Maslow", "ஆபிரகாம் மாஸ்லோ"),
                ("B.F. Skinner", "பி.எஃப். ஸ்கின்னர்"),
            ],
            "Kurt Lewin coined 'Group Dynamics' in the 1940s and established the Research Center for Group Dynamics at MIT.",
            "கர்ட் லெவின் 1940-களில் 'குழு இயங்கியல்' என்ற சொல்லை உருவாக்கி குழு நடத்தைகளை அறிவியல் பூர்வமாக ஆராய்ந்தார்.",
        ),
    ])

    # =========================================================================
    # UNIT VIII: PERSONALITY AND ASSESSMENT
    # =========================================================================
    u8 = "Unit VIII"
    c8 = "Unit VIII: Personality and Assessment"

    items.extend([
        _q(
            u8, c8,
            "The word 'Personality' is derived from the Latin word 'Persona', which originally meant:",
            "'ஆளுமை' (Personality) என்ற சொல் 'Persona' என்ற இலத்தீன் சொல்லிலிருந்து பெறப்பட்டது; இதன் மூலப் பொருள்:",
            "A theatrical mask worn by actors", "நாடக நடிகர்கள் அணியும் முகமூடி",
            [
                ("Inner soul", "உள்ளார்ந்த ஆன்மா"),
                ("Physical strength", "உடல் வலிமை"),
                ("Social status", "சமூக அந்தஸ்து"),
            ],
            "In ancient Roman theatre, 'Persona' referred to the mask actors wore to project a character's role and voice.",
            "பண்டைய ரோமானிய நாடகங்களில் நடிகர்கள் தங்கள் பாத்திரத்தை வெளிப்படுத்த அணிந்த முகமூடியை 'Persona' என்றனர்.",
        ),
        _q(
            u8, c8,
            "In Sigmund Freud's structural model of personality, which component operates on the 'Reality Principle'?",
            "சிக்மண்ட் பிராய்டின் ஆளுமைக் கட்டமைப்பு மாதிரியில் 'யதார்த்த விதியின்' (Reality Principle) அடிப்படையில் செயல்படும் பகுதி எது?",
            "Ego", "அகம் (Ego)",
            [
                ("Id", "அடிமனம் (Id)"),
                ("Superego", "மேல்மனம் (Superego)"),
                ("Libido", "லிபிடோ (Libido)"),
            ],
            "In Freud's model, the Id follows the Pleasure Principle, the Ego mediates via the Reality Principle, and the Superego enforces the Morality Principle.",
            "பிராய்டின் கோட்பாட்டின்படி அடிமனம் (Id) இன்ப விதியிலும், அகம் (Ego) யதார்த்த விதியிலும், மேல்மனம் (Superego) ஒழுக்க விதியிலும் செயல்படும்.",
        ),
        _q(
            u8, c8,
            "Who classified personality traits into 'Cardinal', 'Central', and 'Secondary' traits?",
            "ஆளுமைப் பண்புக்கூறுகளை 'முதன்மை' (Cardinal), 'மைய' (Central) மற்றும் 'துணை' (Secondary) பண்புக்கூறுகளாக வகைப்படுத்தியவர் யார்?",
            "Gordon Allport", "கோர்டன் ஆல்போர்ட்",
            [
                ("Raymond Cattell", "ரேமண்ட் கேட்டல்"),
                ("Hans Eysenck", "ஹான்ஸ் ஐசன்க்"),
                ("Carl Jung", "கார்ல் யுங்"),
            ],
            "Gordon Allport distinguished pervasive Cardinal traits (e.g., Gandhian non-violence), core Central traits (5–10 key descriptors), and situational Secondary traits.",
            "கோர்டன் ஆல்போர்ட் ஆளுமைப் பண்புக்கூறுகளை முதன்மைப் பண்புக்கூறு, மையப் பண்புக்கூறு மற்றும் துணைப் பண்புக்கூறு என மூன்றாகப் பிரித்தார்.",
        ),
        _q(
            u8, c8,
            "Raymond Cattell used factor analysis to develop which famous personality questionnaire?",
            "ரேமண்ட் கேட்டல் காரணிப் பகுப்பாய்வைப் பயன்படுத்தி உருவாக்கிய புகழ்பெற்ற ஆளுமை வினாப்பட்டியல் எது?",
            "16PF (Sixteen Personality Factor Questionnaire)", "16PF (பதினாறு ஆளுமைக் காரணிகள் வினாப்பட்டியல்)",
            [
                ("MMPI-2", "MMPI-2"),
                ("EPQ (Eysenck Personality Questionnaire)", "EPQ (ஐசன்க் ஆளுமை வினாப்பட்டியல்)"),
                ("NEO-PI-R", "NEO-PI-R"),
            ],
            "Cattell narrowed down surface traits to 16 underlying 'Source Traits' measured by the 16PF inventory.",
            "ரேமண்ட் கேட்டல் வெளிப்படைப் பண்புக்கூறுகளிலிருந்து 16 அடிப்படை மூலப் பண்புக்கூறுகளை (Source Traits) அடையாளம் கண்டு 16PF சோதனையை உருவாக்கினார்.",
        ),
        _q(
            u8, c8,
            "In the 'Big Five' (OCEAN) model of personality, the letter 'C' stands for:",
            "ஆளுமையின் 'பிக் ஃபைவ்' (OCEAN) மாதிரியில் 'C' என்ற எழுத்து எதைக் குறிக்கிறது?",
            "Conscientiousness", "மனசாட்சி / கடமையுணர்வு (Conscientiousness)",
            [
                ("Creativity", "படைப்பாற்றல்"),
                ("Conformity", "இணக்கத்தன்மை"),
                ("Charisma", "வசீகரம்"),
            ],
            "OCEAN stands for Openness to experience, Conscientiousness, Extraversion, Agreeableness, and Neuroticism.",
            "OCEAN என்பது அனுபவத் திறந்தநிலை (Openness), கடமையுணர்வு (Conscientiousness), புறமுகத்தன்மை (Extraversion), இணக்கம் (Agreeableness), நரம்புத்தளர்ச்சி/பதற்றம் (Neuroticism) ஆகியவற்றைக் குறிக்கும்.",
        ),
        _q(
            u8, c8,
            "Who classified personality types into 'Introvert' and 'Extrovert'?",
            "ஆளுமையை 'அகமுகர்' (Introvert) மற்றும் 'புறமுகர்' (Extrovert) என வகைப்படுத்திய உளவியலாளர் யார்?",
            "Carl Gustav Jung", "கார்ல் குஸ்டாவ் யுங்",
            [
                ("William Sheldon", "வில்லியம் ஷெல்டன்"),
                ("Ernst Kretschmer", "எர்ன்ஸ்ட் கிரெட்ச்மர்"),
                ("Alfred Adler", "ஆல்ஃபிரட் ஆட்லர்"),
            ],
            "Carl Jung proposed Introversion (inward-focused, reflective) and Extroversion (outward-focused, sociable); later Ambivert was added for balanced types.",
            "கார்ல் யுங் ஆளுமையை அகமுகர் மற்றும் புறமுகர் எனப் பிரித்தார்; இவ்விரண்டின் கலவையானவர் இருமுகர் (Ambivert) எனப்படுவர்.",
        ),
        _q(
            u8, c8,
            "In William Sheldon's somatotype (body-build) theory, a muscular, athletic, and energetic physique is called:",
            "வில்லியம் ஷெல்டனின் உடலமைப்புக் கோட்பாட்டில் தசைப்பிடிப்பான, வலிமையான மற்றும் சுறுசுறுப்பான உடலமைப்பு எவ்வாறு அழைக்கப்படுகிறது?",
            "Mesomorph", "மீசோமார்ப் (Mesomorph)",
            [
                ("Endomorph", "எண்டோமார்ப் (Endomorph)"),
                ("Ectomorph", "எக்டோமார்ப் (Ectomorph)"),
                ("Pyknic", "பிக்னிக் (Pyknic)"),
            ],
            "Sheldon's three body types are Endomorph (soft/round, sociable), Mesomorph (muscular/athletic, assertive), and Ectomorph (thin/fragile, introverted).",
            "ஷெல்டனின் மூன்று உடலமைப்புகள்: எண்டோமார்ப் (பருமனான, இனிமையான), மீசோமார்ப் (தசைப்பிடிப்பான, சுறுசுறுப்பான), எக்டோமார்ப் (மெலிந்த, அகமுகமான).",
        ),
        _q(
            u8, c8,
            "The Rorschach Inkblot Test, a classic projective test of personality, consists of how many standardized inkblot cards?",
            "ஆளுமையை அளவிடும் புகழ்பெற்ற புறத்தேற்றுச் சோதனையான ரோர்ஷாக் மைத்தடச் சோதனையில் எத்தனை தரப்படுத்தப்பட்ட அட்டைகள் உள்ளன?",
            "10 cards (5 black/white, 2 black/white/red, 3 multicolored)", "10 அட்டைகள் (5 கருப்பு-வெள்ளை, 2 கருப்பு-வெள்ளை-சிவப்பு, 3 பலவண்ணம்)",
            [
                ("20 cards", "20 அட்டைகள்"),
                ("30 cards", "30 அட்டைகள்"),
                ("16 cards", "16 அட்டைகள்"),
            ],
            "Hermann Rorschach's 1921 Inkblot Test uses 10 symmetrical inkblot cards to uncover unconscious personality dynamics.",
            "ஹெர்மன் ரோர்ஷாக் 1921-இல் உருவாக்கிய மைத்தடச் சோதனையில் மொத்தம் 10 சமச்சீர் மைத்தட அட்டைகள் உள்ளன.",
        ),
        _q(
            u8, c8,
            "The Thematic Apperception Test (TAT), in which subjects tell stories about ambiguous pictures, was developed by:",
            "தெளிவற்ற படங்களைக் காட்டி கதை சொல்லச் செய்து ஆளுமையை அளவிடும் 'பொருள் உணர் சோதனை' (TAT) யாரால் உருவாக்கப்பட்டது?",
            "Henry Murray and Christiana Morgan", "ஹென்றி முர்ரே மற்றும் கிறிஸ்டியானா மோர்கன்",
            [
                ("Hermann Rorschach", "ஹெர்மன் ரோர்ஷாக்"),
                ("Leopold Bellak", "லியோபோல்ட் பெல்லாக்"),
                ("Carl Jung", "கார்ல் யுங்"),
            ],
            "Henry Murray and Christiana Morgan created TAT (1935) with 30 picture cards + 1 blank card; Leopold Bellak later created CAT (Children's Apperception Test) using animal figures.",
            "ஹென்றி முர்ரே மற்றும் கிறிஸ்டியானா மோர்கன் TAT சோதனையை உருவாக்கினர்; லியோபோல்ட் பெல்லாக் குழந்தைகளுக்கான CAT சோதனையை உருவாக்கினார்.",
        ),
        _q(
            u8, c8,
            "Which type of assessment is conducted DURING the learning process to provide ongoing feedback and improve instruction?",
            "கற்றல் செயல்பாட்டின் போதே தொடர்ந்து பின்னூட்டம் வழங்கி கற்பித்தலை மேம்படுத்த நடத்தப்படும் மதிப்பீடு எது?",
            "Formative Assessment (Assessment for Learning)", "வளரறி மதிப்பீடு (Formative Assessment)",
            [
                ("Summative Assessment (Assessment of Learning)", "தொகுத்தறி மதிப்பீடு (Summative Assessment)"),
                ("Placement Assessment", "இடஒதுக்கீட்டு மதிப்பீடு"),
                ("Normative Certification", "நெறிமுறைச் சான்றிதழ் மதிப்பீடு"),
            ],
            "Formative assessment occurs continuously during instruction to diagnose learning gaps and guide improvement; Summative assessment occurs at the end of a term for grading.",
            "வளரறி மதிப்பீடு கற்பித்தலின் போதே நடத்தப்பட்டு மாணவரின் கற்றல் இடைவெளிகளைச் சரிசெய்ய உதவுகிறது; தொகுத்தறி மதிப்பீடு பருவ இறுதியில் மதிப்பெண் வழங்க நடத்தப்படும்.",
        ),
        _q(
            u8, c8,
            "In educational measurement, the degree to which a test accurately measures what it is intended to measure is called:",
            "கல்வி அளவீட்டில், ஒரு சோதனை எதை அளவிட உருவாக்கப்பட்டதோ அதைத் துல்லியமாக அளவிடும் பண்பு எவ்வாறு அழைக்கப்படுகிறது?",
            "Validity", "ஏற்புடைமை (Validity)",
            [
                ("Reliability", "நம்பகத்தன்மை (Reliability)"),
                ("Objectivity", "புறநிலைத்தன்மை (Objectivity)"),
                ("Usability", "பயன்பாட்டுத் தன்மை (Usability)"),
            ],
            "Validity asks 'Does the test measure what it claims to measure?', whereas Reliability asks 'Does it yield consistent scores across repeated administrations?'",
            "ஏற்புடைமை என்பது சோதனை அதன் நோக்கத்தைச் சரியாக அளவிடுகிறதா என்பதைக் குறிக்கும்; நம்பகத்தன்மை என்பது மீண்டும் மீண்டும் நடத்தும்போது ஒரே மாதிரியான முடிவைத் தருவதைக் குறிக்கும்.",
        ),
        _q(
            u8, c8,
            "In Anderson and Krathwohl's (2001) Revised Bloom's Taxonomy of the Cognitive Domain, which skill occupies the HIGHEST level?",
            "ஆண்டர்சன் மற்றும் கிராத்வோலின் (2001) திருத்தப்பட்ட புளூம் வகைப்பாட்டியலில் அறிவுசார் களத்தின் மிக உயர்ந்த நிலை எது?",
            "Creating", "உருவாக்குதல் (Creating)",
            [
                ("Evaluating", "மதிப்பிடுதல் (Evaluating)"),
                ("Analyzing", "பகுப்பாய்வு செய்தல் (Analyzing)"),
                ("Applying", "பயன்படுத்துதல் (Applying)"),
            ],
            "Revised Bloom's Taxonomy (2001) uses verb forms from lowest to highest: Remember -> Understand -> Apply -> Analyze -> Evaluate -> Create.",
            "திருத்தப்பட்ட புளூம் வகைப்பாட்டில் (2001) அறிவுசார் நிலைகள் கீழிருந்து மேல்: நினைவுகூர்தல் -> புரிதல் -> பயன்படுத்துதல் -> பகுப்பாய்தல் -> மதிப்பிடுதல் -> உருவாக்குதல்.",
        ),
        _q(
            u8, c8,
            "In a perfectly Normal Probability Curve (NPC), what percentage of cases fall within ±1 Standard Deviation (SD) of the Mean?",
            "ஒரு முழுமையான இயல்பு நிகழ்தகவு வளைகோட்டில் (NPC), சராசரியிலிருந்து ±1 திட்ட விலக்கத்திற்குள் (SD) எத்தனை சதவீத மதிப்புகள் அமையும்?",
            "68.26%", "68.26%",
            [
                ("95.44%", "95.44%"),
                ("99.73%", "99.73%"),
                ("50.00%", "50.00%"),
            ],
            "In a Normal Probability Curve, Mean = Median = Mode, and ±1 SD covers 68.26%, ±2 SD covers 95.44%, and ±3 SD covers 99.73% of cases.",
            "இயல்பு நிகழ்தகவு வளைகோட்டில் ±1 திட்ட விலக்கத்திற்குள் 68.26%, ±2 திட்ட விலக்கத்திற்குள் 95.44%, ±3 திட்ட விலக்கத்திற்குள் 99.73% மதிப்புகள் அமையும்.",
        ),
        _q(
            u8, c8,
            "In CCE (Continuous and Comprehensive Evaluation), the word 'Comprehensive' specifically refers to evaluating:",
            "தொடர் மற்றும் முழுமையான மதிப்பீட்டில் (CCE) 'முழுமையான' (Comprehensive) என்ற சொல் குறிப்பாக எதை மதிப்பிடுவதைக் குறிக்கிறது?",
            "Both Scholastic and Co-scholastic aspects of the learner's development", "மாணவரின் பாடத்துறை மற்றும் இணைப்பாடத்துறை ஆகிய இரு வளர்ச்சிகளையும்",
            [
                ("Only written final examinations", "இறுதி எழுத்துத் தேர்வுகளை மட்டுமே"),
                ("Only Mathematics and Science subjects", "கணிதம் மற்றும் அறிவியல் பாடங்களை மட்டுமே"),
                ("Only physical height and weight", "உடல் உயரம் மற்றும் எடையை மட்டுமே"),
            ],
            "In CCE, 'Continuous' denotes regular ongoing assessment, and 'Comprehensive' denotes holistic coverage of scholastic (academic) and co-scholastic (life skills, attitudes, arts, sports) domains.",
            "CCE-இல் 'தொடர்' என்பது தொடர்ச்சியான மதிப்பீட்டையும், 'முழுமையான' என்பது பாடத்துறை மற்றும் இணைப்பாடத்துறை (வாழ்க்கைத் திறன், விளையாட்டு, கலை) இரண்டையும் மதிப்பிடுவதைக் குறிக்கும்.",
        ),
    ])

    # =========================================================================
    # UNIT IX: MENTAL HEALTH AND HYGIENE
    # =========================================================================
    u9 = "Unit IX"
    c9 = "Unit IX: Mental Health and Hygiene"

    items.extend([
        _q(
            u9, c9,
            "Who is regarded as the pioneer of the modern Mental Hygiene Movement and author of 'A Mind That Found Itself' (1908)?",
            "நவீன மனநலப் பாதுகாப்பு இயக்கத்தின் முன்னோடியாகவும் 'A Mind That Found Itself' (1908) நூலின் ஆசிரியராகவும் கருதப்படுபவர் யார்?",
            "Clifford W. Beers", "கிளிஃபோர்ட் டபிள்யூ. பியர்ஸ்",
            [
                ("Hans Selye", "ஹான்ஸ் செலியே"),
                ("Sigmund Freud", "சிக்மண்ட் பிராய்ட்"),
                ("Carl Rogers", "கார்ல் ரோஜர்ஸ்"),
            ],
            "Clifford Beers founded the National Committee for Mental Hygiene after recovering from mental illness, sparking global mental health reform.",
            "கிளிஃபோர்ட் பியர்ஸ் தனது அனுபவத்தை நூலாக எழுதி தேசிய மனநலக் குழுவை நிறுவி நவீன மனநல இயக்கத்திற்கு வித்திட்டார்.",
        ),
        _q(
            u9, c9,
            "Hans Selye, known as the 'Father of Stress Research', described the body's three-stage physiological response to stress as:",
            "'மன அழுத்த ஆய்வின் தந்தை' எனப்படும் ஹான்ஸ் செலியே, மன அழுத்தத்திற்கு உடல் காட்டும் மூன்று நிலை எதிர்வினையை எவ்வாறு அழைத்தார்?",
            "General Adaptation Syndrome (Alarm -> Resistance -> Exhaustion)", "பொது தகவமைப்பு அறிகுறி (எச்சரிக்கை -> எதிர்ப்பு -> தளர்வு)",
            [
                ("Fight-or-Flight Reflex only", "போர் அல்லது தப்பித்தல் அனிச்சை மட்டும்"),
                ("Cognitive Dissonance Syndrome", "அறிவுசார் முரண்பாடு அறிகுறி"),
                ("Psychosocial Crisis Syndrome", "உள-சமூக நெருக்கடி அறிகுறி"),
            ],
            "Hans Selye proposed the General Adaptation Syndrome (GAS) with 3 phases: Alarm reaction, Stage of Resistance, and Stage of Exhaustion.",
            "ஹான்ஸ் செலியேவின் பொது தகவமைப்பு அறிகுறி (GAS) எச்சரிக்கை நிலை, எதிர்ப்பு நிலை மற்றும் தளர்வு நிலை ஆகிய மூன்று கட்டங்களைக் கொண்டது.",
        ),
        _q(
            u9, c9,
            "Positive, motivating stress that enhances focus and performance (such as preparing eagerly for a competition) is termed by Hans Selye as:",
            "கவனத்தையும் செயல்திறனையும் மேம்படுத்தும் நேர்மறையான மன அழுத்தம் (எ.கா. போட்டிக்கு ஆர்வமாகத் தயாராதல்) ஹான்ஸ் செலியேவால் எவ்வாறு அழைக்கப்படுகிறது?",
            "Eustress", "நல்லழுத்தம் (Eustress)",
            [
                ("Distress", "துன்ப அழுத்தம் (Distress)"),
                ("Burnout", "மனச்சோர்வு (Burnout)"),
                ("Neurosis", "நரம்புத் தளர்ச்சி"),
            ],
            "Eustress is beneficial, manageable stress that motivates action, whereas Distress is harmful, overwhelming stress.",
            "செயல்திறனைத் தூண்டும் ஆக்கப்பூர்வமான மன அழுத்தம் நல்லழுத்தம் (Eustress); தீங்கு விளைவிக்கும் மன அழுத்தம் துன்ப அழுத்தம் (Distress) ஆகும்.",
        ),
        _q(
            u9, c9,
            "According to the Rights of Persons with Disabilities (RPWD) Act, 2016 in India, how many categories of benchmark disabilities are legally recognized?",
            "இந்தியாவின் மாற்றுத்திறனாளிகள் உரிமைகள் சட்டம் (RPWD Act, 2016) எத்தனை வகையான மாற்றுத்திறன்களைச் சட்டப்பூர்வமாக அங்கீகரிக்கிறது?",
            "21 disabilities", "21 மாற்றுத்திறன்கள்",
            [
                ("7 disabilities", "7 மாற்றுத்திறன்கள்"),
                ("12 disabilities", "12 மாற்றுத்திறன்கள்"),
                ("15 disabilities", "15 மாற்றுத்திறன்கள்"),
            ],
            "The RPWD Act 2016 replaced the 1995 PWD Act (which listed 7 disabilities) and expanded recognition to 21 disabilities including Specific Learning Disabilities and Autism.",
            "1995 சட்டத்தில் இருந்த 7 மாற்றுத்திறன்களை 2016 RPWD சட்டம் 21 ஆக விரிவுபடுத்தியது; இதில் குறிப்பிட்ட கற்றல் குறைபாடுகள் மற்றும் ஆட்டிசம் ஆகியவையும் அடங்கும்.",
        ),
        _q(
            u9, c9,
            "Under the Right to Education (RTE) Act, 2009, free and compulsory education is a fundamental right for all children aged:",
            "கல்வி உரிமைச் சட்டம் (RTE Act, 2009) எந்த வயதுடைய அனைத்துக் குழந்தைகளுக்கும் இலவச மற்றும் கட்டாயக் கல்வியை அடிப்படை உரிமையாக வழங்குகிறது?",
            "6 to 14 years", "6 முதல் 14 வயது",
            [
                ("3 to 10 years", "3 முதல் 10 வயது"),
                ("5 to 12 years", "5 முதல் 12 வயது"),
                ("6 to 18 years", "6 முதல் 18 வயது"),
            ],
            "Under Article 21A and the RTE Act 2009, every child aged 6–14 has the right to free and compulsory elementary education (and up to age 18 for children with disabilities under RPWD).",
            "அரசியலமைப்புப் பிரிவு 21A மற்றும் RTE 2009 சட்டத்தின்படி 6 முதல் 14 வயதுடைய அனைத்துக் குழந்தைகளுக்கும் இலவச கட்டாயத் தொடக்கக் கல்வி அடிப்படை உரிமையாகும்.",
        ),
        _q(
            u9, c9,
            "Section 12(1)(c) of the RTE Act, 2009 mandates that private unaided non-minority schools reserve what percentage of entry-level seats for economically weaker and disadvantaged groups?",
            "RTE 2009 சட்டத்தின் பிரிவு 12(1)(c) படி, தனியார் உதவிபெறாத பள்ளிகள் நுழைவு வகுப்பில் எத்தனை சதவீத இடங்களைப் பொருளாதாரத்தில் பின்தங்கிய மற்றும் வாய்ப்பு மறுக்கப்பட்ட குழந்தைகளுக்கு ஒதுக்க வேண்டும்?",
            "25%", "25%",
            [
                ("10%", "10%"),
                ("15%", "15%"),
                ("50%", "50%"),
            ],
            "Section 12(1)(c) of RTE 2009 mandates 25% reservation at entry level in private unaided schools to promote social inclusion.",
            "சமூக உள்ளடக்கத்தை ஊக்குவிக்க தனியார் உதவிபெறாத பள்ளிகளில் நுழைவு வகுப்பில் 25% இடஒதுக்கீட்டை RTE பிரிவு 12(1)(c) கட்டாயமாக்குகிறது.",
        ),
        _q(
            u9, c9,
            "What is the prescribed Pupil-Teacher Ratio (PTR) for upper primary classes (Classes VI to VIII) under the RTE Act, 2009?",
            "RTE 2009 சட்டத்தின்படி உயர் தொடக்க வகுப்புகளுக்கு (6 முதல் 8-ஆம் வகுப்பு) பரிந்துரைக்கப்பட்ட மாணவர்-ஆசிரியர் விகிதம் (PTR) என்ன?",
            "35 : 1", "35 : 1",
            [
                ("30 : 1", "30 : 1"),
                ("40 : 1", "40 : 1"),
                ("20 : 1", "20 : 1"),
            ],
            "RTE 2009 specifies a PTR of 30:1 for Primary classes (I–V) and 35:1 for Upper Primary classes (VI–VIII).",
            "RTE 2009 சட்டத்தின்படி தொடக்கப் பள்ளிகளுக்கு (1-5) 30:1 மற்றும் நடுநிலைப் பள்ளிகளுக்கு (6-8) 35:1 என்பது மாணவர்-ஆசிரியர் விகிதமாகும்.",
        ),
        _q(
            u9, c9,
            "The National Education Policy (NEP) 2020 replaces the traditional 10+2 school curriculum structure with which new pedagogical structure?",
            "தேசியக் கல்விக் கொள்கை (NEP) 2020 பாரம்பரிய 10+2 பள்ளிக் கல்வி அமைப்பிற்குப் பதிலாக எந்தப் புதிய கல்வி அமைப்பைப் பரிந்துரைக்கிறது?",
            "5 + 3 + 3 + 4", "5 + 3 + 3 + 4",
            [
                ("5 + 3 + 2 + 2", "5 + 3 + 2 + 2"),
                ("4 + 4 + 4 + 3", "4 + 4 + 4 + 3"),
                ("6 + 3 + 3 + 2", "6 + 3 + 3 + 2"),
            ],
            "NEP 2020 introduces the 5+3+3+4 structure: Foundational (5 yrs, ages 3–8), Preparatory (3 yrs, ages 8–11), Middle (3 yrs, ages 11–14), and Secondary (4 yrs, ages 14–18).",
            "NEP 2020 அமைப்பு: அடிப்படை (5 ஆண்டுகள்), ஆயத்த (3 ஆண்டுகள்), நடுநிலை (3 ஆண்டுகள்) மற்றும் மேல்நிலை (4 ஆண்டுகள்) என 5+3+3+4 ஆகப் பிரிக்கப்பட்டுள்ளது.",
        ),
        _q(
            u9, c9,
            "The National Curriculum Framework (NCF) 2005 is grounded in which educational philosophy and guided by which report?",
            "தேசியப் பாடத்திட்ட வடிவமைப்பு (NCF) 2005 எந்தக் கல்வித் தத்துவத்தை அடிப்படையாகக் கொண்டது மற்றும் எந்த அறிக்கையால் வழிநடத்தப்பட்டது?",
            "Constructivism; 'Learning Without Burden' (Yash Pal Committee Report)", "கட்டமைப்பியல் (Constructivism); 'சுமையற்ற கற்றல்' (யஷ்பால் குழு அறிக்கை)",
            [
                ("Behaviourism; Kothari Commission Report", "நடத்தையியல்; கோத்தாரி குழு அறிக்கை"),
                ("Idealism; Mudaliar Commission Report", "கருத்துமுதல்வாதம்; முதலியார் குழு அறிக்கை"),
                ("Essentialism; Radhakrishnan Commission Report", "அடிப்படைவாதம்; ராதாகிருஷ்ணன் குழு அறிக்கை"),
            ],
            "NCF 2005 draws on the Yash Pal Committee's 'Learning Without Burden' (1993) and promotes child-centered Constructivist learning connected to life outside school.",
            "NCF 2005 யஷ்பால் குழுவின் 'சுமையற்ற கற்றல்' அறிக்கையை அடிப்படையாகக் கொண்டு குழந்தை மையக் கட்டமைப்பியல் கற்றலை வலியுறுத்துகிறது.",
        ),
        _q(
            u9, c9,
            "What is the core philosophy of 'Inclusive Education'?",
            "'உள்ளடக்கிய கல்வி' (Inclusive Education) என்பதன் மையத் தத்துவம் என்ன?",
            "Educating all children—with and without disabilities—together in regular classrooms by adapting the system to the child", "மாற்றுத்திறனுடைய மற்றும் பிற அனைத்துக் குழந்தைகளையும் ஒரே வழக்கமான வகுப்பறையில் கல்வி அமைப்பை மாற்றியமைத்துக் கற்பித்தல்",
            [
                ("Placing children with disabilities exclusively in separate residential special schools", "மாற்றுத்திறன் குழந்தைகளைத் தனி சிறப்புப் பள்ளிகளில் மட்டுமே சேர்த்தல்"),
                ("Admitting children with disabilities only if they adapt without any support", "எந்த உதவியும் இன்றித் தாமாகப் பொருந்திக்கொள்ளும் குழந்தைகளை மட்டுமே சேர்த்தல்"),
                ("Providing separate syllabi with lower expectations for all girls", "மாணவிகளுக்கு மட்டும் குறைந்த எதிர்பார்ப்பு கொண்ட தனிப் பாடத்திட்டம் வழங்குதல்"),
            ],
            "Inclusive education transforms the school environment, pedagogy, and assessment to welcome and support every learner regardless of ability, language, or background.",
            "உள்ளடக்கிய கல்வி என்பது குழந்தையைப் பள்ளிக்கு ஏற்ப மாற்றுவதற்குப் பதிலாக, அனைத்துக் குழந்தைகளின் தேவைகளுக்கும் ஏற்ப பள்ளி அமைப்பையும் கற்பித்தலையும் மாற்றியமைப்பதாகும்.",
        ),
        _q(
            u9, c9,
            "In NEP 2020, 'PARAKH' refers to the newly established National Assessment Centre. What does PARAKH stand for?",
            "NEP 2020-இல் நிறுவப்பட்ட தேசிய மதிப்பீட்டு மையமான 'PARAKH' என்பதன் விரிவாக்கம் என்ன?",
            "Performance Assessment, Review, and Analysis of Knowledge for Holistic Development", "Performance Assessment, Review, and Analysis of Knowledge for Holistic Development",
            [
                ("Primary Assessment and Research for Academic Knowledge Hub", "Primary Assessment and Research for Academic Knowledge Hub"),
                ("Pedagogical Analysis and Reform for Adult Knowledge Hierarchy", "Pedagogical Analysis and Reform for Adult Knowledge Hierarchy"),
                ("Public Accreditation and Ranking of Academic Knowledge Houses", "Public Accreditation and Ranking of Academic Knowledge Houses"),
            ],
            "PARAKH sets norms, standards, and guidelines for student assessment and evaluation across all recognized school boards in India.",
            "இந்தியாவின் அனைத்துப் பள்ளி வாரியங்களுக்கும் மாணவர் மதிப்பீட்டுத் தரநிலைகளை அமைக்க PARAKH என்ற தேசிய மதிப்பீட்டு மையம் நிறுவப்பட்டுள்ளது.",
        ),
        _q(
            u9, c9,
            "What does 'IEP' stand for in Special and Inclusive Education?",
            "சிறப்பு மற்றும் உள்ளடக்கிய கல்வியில் 'IEP' என்பதன் விரிவாக்கம் என்ன?",
            "Individualized Education Program", "தனிப்பயனாக்கப்பட்ட கல்வித் திட்டம் (Individualized Education Program)",
            [
                ("Integrated Examination Pattern", "ஒருங்கிணைந்த தேர்வு முறை"),
                ("Institutional Evaluation Policy", "நிறுவன மதிப்பீட்டுக் கொள்கை"),
                ("Internal Enrichment Procedure", "அக மேம்பாட்டு நடைமுறை"),
            ],
            "An Individualized Education Program (IEP) is a tailored written plan detailing specific learning goals, accommodations, and support services for a child with special needs.",
            "IEP என்பது சிறப்புத் தேவையுடைய ஒவ்வொரு மாணவருக்கும் தனிப்பட்ட கற்றல் இலக்குகள் மற்றும் துணைச் சேவைகளை வரையறுக்கும் கல்வித் திட்டமாகும்.",
        ),
    ])

    # =========================================================================
    # UNIT X: GUIDANCE AND COUNSELLING
    # =========================================================================
    u10 = "Unit X"
    c10 = "Unit X: Guidance and Counselling"

    items.extend([
        _q(
            u10, c10,
            "Who is widely known as the 'Father of Vocational Guidance'?",
            "'தொழில் வழிகாட்டலின் தந்தை' (Father of Vocational Guidance) எனப் பரவலாக அறியப்படுபவர் யார்?",
            "Frank Parsons", "ஃபிராங்க் பார்சன்ஸ்",
            [
                ("Carl Rogers", "கார்ல் ரோஜர்ஸ்"),
                ("E.G. Williamson", "இ.ஜி. வில்லியம்சன்"),
                ("F.C. Thorne", "எஃப்.சி. தார்ன்"),
            ],
            "Frank Parsons founded the Boston Vocational Bureau in 1908 and authored 'Choosing a Vocation', establishing the trait-and-factor approach to vocational guidance.",
            "ஃபிராங்க் பார்சன்ஸ் 1908-இல் பாஸ்டன் தொழில் வழிகாட்டல் அலுவலகத்தை நிறுவி 'Choosing a Vocation' நூலை எழுதியதால் தொழில் வழிகாட்டலின் தந்தை எனப்படுகிறார்.",
        ),
        _q(
            u10, c10,
            "Who is the chief exponent of 'Directive Counselling' (Counsellor-centered counselling)?",
            "'நெறிப்படுத்தும் அறிவுரை பகர்தல்' (Directive Counselling - அறிவுரையாளர் மைய முறை) முறையின் முதன்மை ஆதரவாளர் யார்?",
            "E.G. Williamson", "இ.ஜி. வில்லியம்சன்",
            [
                ("Carl Rogers", "கார்ல் ரோஜர்ஸ்"),
                ("F.C. Thorne", "எஃப்.சி. தார்ன்"),
                ("Sigmund Freud", "சிக்மண்ட் பிராய்ட்"),
            ],
            "E.G. Williamson advocated Directive (Prescriptive) Counselling, where the counsellor takes an active diagnostic and advisory role through 6 steps: Analysis, Synthesis, Diagnosis, Prognosis, Counselling, Follow-up.",
            "இ.ஜி. வில்லியம்சன் அறிவுரையாளர் மையப்படுத்தப்பட்ட நெறிப்படுத்தும் அறிவுரை பகர்தலை முன்வைத்தார்; இதில் பகுப்பாய்வு முதல் பின்தொடர்தல் வரை 6 படிகள் உள்ளன.",
        ),
        _q(
            u10, c10,
            "Carl Rogers developed 'Non-Directive Counselling' (Client-Centered Therapy), which emphasizes:",
            "கார்ல் ரோஜர்ஸ் உருவாக்கிய 'நெறிப்படுத்தா அறிவுரை பகர்தல்' (Client-Centered Counselling) எதை வலியுறுத்துகிறது?",
            "Unconditional positive regard, empathy, and allowing the client to find their own solutions", "நிபந்தனையற்ற நேர்மறை ஏற்பு, பிறர் உணர்வு அறிதல் மற்றும் அறிவுரை நாடுநர் தானே தீர்வு காண உதவுதல்",
            [
                ("Strict diagnosis and direct commands by the counsellor", "அறிவுரையாளரின் கடுமையான நோயறிதல் மற்றும் நேரடிக் கட்டளைகள்"),
                ("Hypnosis and free association of childhood trauma", "ஹிப்னாடிசம் மற்றும் குழந்தைப் பருவ அதிர்ச்சிகளின் சுதந்திர இணைப்பு"),
                ("Punishment of maladaptive habits", "தவறான பழக்கங்களைத் தண்டித்தல்"),
            ],
            "Carl Rogers' Client-Centered approach trusts the client's capacity for self-direction when provided with genuineness, empathy, and unconditional positive regard.",
            "கார்ல் ரோஜர்ஸின் முறை நிபந்தனையற்ற நேர்மறை ஏற்பு மற்றும் அனுதாபப் புரிதல் மூலம் அறிவுரை நாடுநர் தன் பிரச்சினைக்குத் தானே தீர்வு காண உதவுகிறது.",
        ),
        _q(
            u10, c10,
            "Who pioneered 'Eclectic Counselling', combining the best techniques of both directive and non-directive approaches according to the client's need?",
            "அறிவுரை நாடுநரின் தேவைக்கேற்ப நெறிப்படுத்தும் மற்றும் நெறிப்படுத்தா முறைகளின் சிறந்த உத்திகளை இணைக்கும் 'கலப்பு அறிவுரை பகர்தலை' (Eclectic Counselling) உருவாக்கியவர் யார்?",
            "F.C. Thorne", "எஃப்.சி. தார்ன்",
            [
                ("E.G. Williamson", "இ.ஜி. வில்லியம்சன்"),
                ("Carl Rogers", "கார்ல் ரோஜர்ஸ்"),
                ("Frank Parsons", "ஃபிராங்க் பார்சன்ஸ்"),
            ],
            "Frederick C. Thorne introduced Eclectic Counselling as a flexible middle ground that adapts methods to each individual case.",
            "எஃப்.சி. தார்ன் சூழலுக்கும் நபருக்கும் ஏற்ப நெறிப்படுத்தும் மற்றும் நெறிப்படுத்தா முறைகளை நெகிழ்வாக இணைக்கும் கலப்பு அறிவுரை பகர்தலை அறிமுகப்படுத்தினார்.",
        ),
        _q(
            u10, c10,
            "How does 'Guidance' fundamentally differ from 'Counselling'?",
            "'வழிகாட்டல்' (Guidance) என்பது 'அறிவுரை பகர்தலிலிருந்து' (Counselling) அடிப்படையில் எவ்வாறு வேறுபடுகிறது?",
            "Guidance is broader, preventive, and can be given in groups; Counselling is specialized, remedial/therapeutic, and usually one-to-one", "வழிகாட்டல் பரந்தது, தடுப்பு சார்ந்தது, குழுவிலும் வழங்கலாம்; அறிவுரை பகர்தல் சிறப்புத் திறன் சார்ந்தது, தீர்வு நோக்கிலானது, பொதுவாகத் தனிநபர் சார்ந்தது",
            [
                ("Guidance requires a medical psychiatrist; Counselling can be done by any peer", "வழிகாட்டலுக்கு மனநல மருத்துவர் தேவை; அறிவுரை பகர்தலை யார் வேண்டுமானாலும் செய்யலாம்"),
                ("Counselling is broader and includes Guidance as a small part", "அறிவுரை பகர்தல் பரந்தது; வழிகாட்டல் அதன் சிறிய பகுதி"),
                ("There is no difference between Guidance and Counselling", "வழிகாட்டலுக்கும் அறிவுரை பகர்தலுக்கும் எந்த வேறுபாடும் இல்லை"),
            ],
            "Counselling is the heart of the broader Guidance program—it is an intimate, specialized face-to-face process addressing deeper emotional or personal adjustments.",
            "வழிகாட்டல் என்ற பரந்த சேவையின் இதயமாக அறிவுரை பகர்தல் விளங்குகிறது; இது ஆழமான தனிப்பட்ட மற்றும் மனவெழுச்சிப் பிரச்சினைகளைத் தீர்க்கும் சிறப்பு நேர்முகச் செயல்முறையாகும்.",
        ),
        _q(
            u10, c10,
            "A permanent, comprehensive school record containing a student's academic marks, attendance, health history, family background, and co-curricular achievements over years is called a:",
            "ஒரு மாணவரின் பல ஆண்டு கால மதிப்பெண்கள், வருகை, உடல்நலம், குடும்பப் பின்னணி மற்றும் இணைப்பாடச் சாதனைகளைத் தொடர்ந்து பதிவு செய்யும் ஆவணம் எது?",
            "Cumulative Record Card (CRC)", "திரள் பதிவேடு (Cumulative Record Card)",
            [
                ("Anecdotal Record", "நிகழ்வுப் பதிவேடு (Anecdotal Record)"),
                ("Sociogram", "சமூக வரைபடம்"),
                ("Checklist", "சரிபார்ப்புப் பட்டியல்"),
            ],
            "A Cumulative Record Card maintains a continuous, longitudinal profile of a student throughout their school years to aid educational and vocational guidance.",
            "திரள் பதிவேடு மாணவரின் பள்ளி ஆண்டுகள் முழுவதுமான கல்வி, உடல்நலம் மற்றும் வளர்ச்சி விவரங்களைத் தொகுத்து வழிகாட்டலுக்கு உதவுகிறது.",
        ),
        _q(
            u10, c10,
            "A teacher writes a brief, objective factual description of a single significant behaviour incident observed in a student (without jumping to conclusions). This tool is called an:",
            "மாணவரிடம் கண்ட ஒரு முக்கிய நடத்தை நிகழ்வை ஆசிரியர் எந்த முன்முடிவும் இன்றிச் சுருக்கமாகவும் புறநிலையாகவும் எழுதி வைக்கும் கருவி எது?",
            "Anecdotal Record", "நிகழ்வுப் பதிவேடு (Anecdotal Record)",
            [
                ("Cumulative Record", "திரள் பதிவேடு"),
                ("Intelligence Test", "நுண்ணறிவுச் சோதனை"),
                ("Rating Scale", "தர அளவுகோல்"),
            ],
            "An Anecdotal Record captures specific, meaningful behavioural episodes objectively as they occur, helping teachers identify patterns over time.",
            "நிகழ்வுப் பதிவேடு என்பது மாணவரின் குறிப்பிடத்தக்க நடத்தை நிகழ்வுகளை நிகழ்ந்தபடியே புறநிலையாகப் பதிவு செய்யும் தரமதிப்பீட்டுக் கருவியாகும்.",
        ),
        _q(
            u10, c10,
            "Helping a Class 10 student choose between Science, Commerce, and Humanities streams based on their aptitude, interest, and academic record is an example of:",
            "10-ஆம் வகுப்பு மாணவரின் நாட்டம், ஆர்வம் மற்றும் கல்விப் பதிவின் அடிப்படையில் அறிவியல், வணிகம் அல்லது கலைப் பிரிவைத் தேர்ந்தெடுக்க உதவுவது எவ்வகை வழிகாட்டல்?",
            "Educational Guidance", "கல்வி வழிகாட்டல் (Educational Guidance)",
            [
                ("Personal-Emotional Guidance", "தனிநபர் மனவெழுச்சி வழிகாட்டல்"),
                ("Health Guidance", "உடல்நல வழிகாட்டல்"),
                ("Avocational Guidance", "ஓய்வுநேர வழிகாட்டல்"),
            ],
            "Educational guidance assists students in selecting appropriate courses, streams, study habits, and overcoming academic difficulties.",
            "பாடப்பிரிவு தேர்வு, கற்கும் பழக்கவழக்கங்கள் மற்றும் கல்விச் சிக்கல்களைத் தீர்க்க உதவுவது கல்வி வழிகாட்டல் ஆகும்.",
        ),
        _q(
            u10, c10,
            "Which of the following is a 'Non-Standardized' (Non-testing) technique used in school guidance programs?",
            "பின்வருவனவற்றில் பள்ளி வழிகாட்டல் திட்டங்களில் பயன்படும் 'தரப்படுத்தப்படாத' (Non-standardized) உத்தி எது?",
            "Autobiography and Anecdotal Record", "சுயசரிதை மற்றும் நிகழ்வுப் பதிவேடு",
            [
                ("Differential Aptitude Test (DAT)", "வேறுபட்ட நாட்டச் சோதனை (DAT)"),
                ("Stanford-Binet Intelligence Scale", "ஸ்டான்ஃபோர்ட்-பினே நுண்ணறிவு அளவுகோல்"),
                ("16PF Personality Inventory", "16PF ஆளுமைப் பட்டியல்"),
            ],
            "Guidance tools are grouped into Standardized Testing techniques (intelligence, aptitude, achievement tests) and Non-testing techniques (interview, observation, case study, autobiography, anecdotal record).",
            "வழிகாட்டல் கருவிகளில் சுயசரிதை, நிகழ்வுப் பதிவேடு, நேர்காணல் மற்றும் தனியாள் ஆய்வு ஆகியவை தரப்படுத்தப்படாத (சோதனை அல்லாத) உத்திகளாகும்.",
        ),
        _q(
            u10, c10,
            "In counselling, establishing a warm, trusting, and non-judgmental emotional relationship between counsellor and client at the very beginning is called:",
            "அறிவுரை பகர்தலின் தொடக்கத்திலேயே அறிவுரையாளருக்கும் அறிவுரை நாடுநருக்கும் இடையே நம்பிக்கையான, இனிமையான நல்லுறவை உருவாக்குவது எவ்வாறு அழைக்கப்படுகிறது?",
            "Building Rapport", "நல்லிணக்கம் உருவாக்குதல் (Building Rapport)",
            [
                ("Prognosis", "முன்கணிப்பு"),
                ("Transference", "இடமாற்றம்"),
                ("Conditioning", "ஆக்கநிலையிறுத்தம்"),
            ],
            "Rapport is the foundation of effective counselling; without trust and emotional safety, the client will not open up honestly.",
            "நல்லிணக்கம் (Rapport) என்பது பயனுள்ள அறிவுரை பகர்தலின் அடித்தளமாகும்; நம்பிக்கையான சூழல் இருந்தால் மட்டுமே மாணவர் தன் பிரச்சினையை மனம் திறந்து கூறுவார்.",
        ),
        _q(
            u10, c10,
            "Which sequence correctly lists E.G. Williamson's six steps of Directive Counselling?",
            "இ.ஜி. வில்லியம்சனின் நெறிப்படுத்தும் அறிவுரை பகர்தலின் ஆறு படிகளின் சரியான வரிசை எது?",
            "Analysis -> Synthesis -> Diagnosis -> Prognosis -> Counselling -> Follow-up", "பகுப்பாய்வு -> தொகுப்பாய்வு -> நோயறிதல் -> முன்கணிப்பு -> அறிவுரை பகர்தல் -> பின்தொடர்தல்",
            [
                ("Diagnosis -> Analysis -> Follow-up -> Synthesis -> Counselling -> Prognosis", "நோயறிதல் -> பகுப்பாய்வு -> பின்தொடர்தல் -> தொகுப்பாய்வு -> அறிவுரை பகர்தல் -> முன்கணிப்பு"),
                ("Counselling -> Analysis -> Prognosis -> Diagnosis -> Synthesis -> Follow-up", "அறிவுரை பகர்தல் -> பகுப்பாய்வு -> முன்கணிப்பு -> நோயறிதல் -> தொகுப்பாய்வு -> பின்தொடர்தல்"),
                ("Synthesis -> Follow-up -> Analysis -> Diagnosis -> Counselling -> Prognosis", "தொகுப்பாய்வு -> பின்தொடர்தல் -> பகுப்பாய்வு -> நோயறிதல் -> அறிவுரை பகர்தல் -> முன்கணிப்பு"),
            ],
            "Williamson's 6 steps: (1) Analysis (data collection), (2) Synthesis (summarizing), (3) Diagnosis (identifying cause), (4) Prognosis (predicting outcome), (5) Counselling (treatment), (6) Follow-up.",
            "வில்லியம்சனின் 6 படிகள்: பகுப்பாய்வு (தரவு சேகரிப்பு), தொகுப்பாய்வு, நோயறிதல் (காரணம் அறிதல்), முன்கணிப்பு, அறிவுரை பகர்தல் மற்றும் பின்தொடர்தல்.",
        ),
        _q(
            u10, c10,
            "What is the primary goal of 'Follow-up Service' in a school guidance program?",
            "பள்ளி வழிகாட்டல் திட்டத்தில் 'பின்தொடர்தல் சேவையின்' (Follow-up Service) முதன்மை நோக்கம் என்ன?",
            "Evaluating the effectiveness of guidance and ensuring the student's sustained adjustment and progress", "வழிகாட்டலின் பயனை மதிப்பிடுதல் மற்றும் மாணவரின் தொடர்ச்சியான இணக்கத்தையும் முன்னேற்றத்தையும் உறுதி செய்தல்",
            [
                ("Punishing students who failed to follow advice", "அறிவுரையைப் பின்பற்றாத மாணவர்களைத் தண்டித்தல்"),
                ("Collecting school tuition fees on time", "பள்ளிக் கட்டணத்தை உரிய நேரத்தில் வசூலித்தல்"),
                ("Replacing classroom teachers with counsellors", "வகுப்பறை ஆசிரியர்களுக்குப் பதிலாக அறிவுரையாளர்களை நியமித்தல்"),
            ],
            "Follow-up service checks how well former or current students are adjusting after guidance/placement and helps refine school guidance services.",
            "வழிகாட்டல் பெற்ற பிறகு மாணவர் எவ்வளவு சிறப்பாக முன்னேறியுள்ளார் என்பதைத் தொடர்ந்து கண்காணித்துத் தேவைப்பட்டால் மீண்டும் உதவுவதே பின்தொடர்தல் சேவையின் நோக்கம்.",
        ),
    ])

    return items


# =============================================================================
# PROGRAMMATIC & STRUCTURED SCENARIO GENERATORS
# =============================================================================


def _gen_iq_calculations() -> list[dict]:
    """Unit VI: 28 IQ formula calculation problems (forward IQ, reverse MA, reverse CA)."""
    items = []
    u6 = "Unit VI"
    c6 = "Unit VI: Intelligence and Creativity"

    # 20 forward IQ calculation pairs: (MA, CA, IQ)
    forward_cases = [
        (12, 10, 120), (15, 10, 150), (9, 12, 75), (14, 10, 140), (8, 10, 80),
        (10, 10, 100), (13, 10, 130), (11, 10, 110), (6, 8, 75), (10, 8, 125),
        (12, 8, 150), (9, 10, 90), (15, 12, 125), (18, 12, 150), (12, 15, 80),
        (14, 8, 175), (7, 10, 70), (16, 10, 160), (9, 6, 150), (12, 16, 75),
    ]
    for ma, ca, iq in forward_cases:
        # Build 3 distinct plausible integer distractors
        cand = [iq - 10, iq + 10, iq - 20, iq + 15, round((ca / ma) * 100)]
        dists = []
        seen = {iq}
        for val in cand:
            if val > 20 and val not in seen:
                seen.add(val)
                dists.append((str(val), str(val)))
            if len(dists) == 3:
                break
        items.append(_q(
            u6, c6,
            f"If a child has a Mental Age (MA) of {ma} years and a Chronological Age (CA) of {ca} years, what is the child's IQ?",
            f"ஒரு குழந்தையின் மனவயது (MA) {ma} ஆண்டுகள் மற்றும் காலவயது (CA) {ca} ஆண்டுகள் எனில், அக்குழந்தையின் நுண்ணறிவு ஈவு (IQ) என்ன?",
            str(iq), str(iq),
            dists,
            f"Using Terman's formula, IQ = (MA / CA) × 100 = ({ma} / {ca}) × 100 = {iq}.",
            f"டெர்மனின் சூத்திரப்படி, IQ = (மனவயது / காலவயது) × 100 = ({ma} / {ca}) × 100 = {iq}.",
        ))

    # 8 reverse calculation problems (find MA or find CA)
    reverse_ma = [
        (120, 10, 12), (125, 8, 10), (140, 10, 14), (80, 15, 12),
    ]
    for iq, ca, ma in reverse_ma:
        dists = [(f"{ma - 2} years", f"{ma - 2} ஆண்டுகள்"), (f"{ma + 2} years", f"{ma + 2} ஆண்டுகள்"), (f"{ma + 4} years", f"{ma + 4} ஆண்டுகள்")]
        items.append(_q(
            u6, c6,
            f"A student with a Chronological Age (CA) of {ca} years has an IQ of {iq}. What is the student's Mental Age (MA)?",
            f"{ca} ஆண்டுகள் காலவயது (CA) கொண்ட ஒரு மாணவரின் நுண்ணறிவு ஈவு (IQ) {iq} எனில், அவரது மனவயது (MA) என்ன?",
            f"{ma} years", f"{ma} ஆண்டுகள்",
            dists,
            f"Since IQ = (MA / CA) × 100, MA = (IQ × CA) / 100 = ({iq} × {ca}) / 100 = {ma} years.",
            f"IQ = (MA / CA) × 100 என்பதால், மனவயது MA = ({iq} × {ca}) / 100 = {ma} ஆண்டுகள்.",
        ))

    reverse_ca = [
        (120, 12, 10), (150, 15, 10), (80, 8, 10), (125, 15, 12),
    ]
    for iq, ma, ca in reverse_ca:
        dists = [(f"{ca - 2} years", f"{ca - 2} ஆண்டுகள்"), (f"{ca + 2} years", f"{ca + 2} ஆண்டுகள்"), (f"{ca + 4} years", f"{ca + 4} ஆண்டுகள்")]
        items.append(_q(
            u6, c6,
            f"If a learner's Mental Age (MA) is {ma} years and IQ is {iq}, what is the learner's Chronological Age (CA)?",
            f"ஒரு மாணவரின் மனவயது (MA) {ma} ஆண்டுகள் மற்றும் நுண்ணறிவு ஈவு (IQ) {iq} எனில், அவரது காலவயது (CA) என்ன?",
            f"{ca} years", f"{ca} ஆண்டுகள்",
            dists,
            f"From IQ = (MA / CA) × 100, CA = (MA × 100) / IQ = ({ma} × 100) / {iq} = {ca} years.",
            f"IQ = (MA / CA) × 100 என்பதால், காலவயது CA = ({ma} × 100) / {iq} = {ca} ஆண்டுகள்.",
        ))

    return items


def _gen_iq_classification() -> list[dict]:
    """Unit VI: 8 Terman IQ classification questions."""
    u6 = "Unit VI"
    c6 = "Unit VI: Intelligence and Creativity"
    categories = [
        ("145", "Genius / Near Genius (140 and above)", "மேதை / மீத்திறன் (140 மற்றும் அதற்கு மேல்)"),
        ("130", "Very Superior (120–139)", "மிக உயர்ந்த நுண்ணறிவு (120–139)"),
        ("115", "Superior / High Average (110–119)", "உயர்ந்த நுண்ணறிவு (110–119)"),
        ("100", "Normal / Average (90–109)", "சராசரி நுண்ணறிவு (90–109)"),
        ("85", "Dull / Low Average (80–89)", "மந்தமான / குறைந்த சராசரி (80–89)"),
        ("74", "Borderline Deficiency (70–79)", "எல்லைக்கோட்டுக் குறைபாடு (70–79)"),
        ("60", "Mild Intellectual Disability / Moron (50–69)", "லேசான அறிவுசார் குறைபாடு (50–69)"),
        ("35", "Moderate / Severe Intellectual Disability (Below 50)", "மிதமான / தீவிர அறிவுசார் குறைபாடு (50-க்குக் கீழ்)"),
    ]
    items = []
    for idx, (score, label_en, label_ta) in enumerate(categories):
        others = [(categories[j][1], categories[j][2]) for j in range(len(categories)) if j != idx]
        dists = [others[(idx + 1) % len(others)], others[(idx + 3) % len(others)], others[(idx + 5) % len(others)]]
        items.append(_q(
            u6, c6,
            f"According to Terman's classic IQ classification table, a student scoring an IQ of {score} falls under which category?",
            f"டெர்மனின் நுண்ணறிவு ஈவு வகைப்பாட்டின்படி, {score} என்ற நுண்ணறிவு ஈவு (IQ) பெறும் மாணவர் எந்தப் பிரிவில் வருவார்?",
            label_en, label_ta,
            dists,
            f"In Terman's classification, an IQ score of {score} corresponds to the '{label_en}' category.",
            f"டெர்மனின் வகைப்பாட்டின்படி {score} என்ற நுண்ணறிவு ஈவு '{label_ta}' பிரிவில் அடங்கும்.",
        ))
    return items


def _gen_erikson_stages() -> list[dict]:
    """Unit IV: 16 Erikson psychosocial stage-crisis and age-virtue questions."""
    u4 = "Unit IV"
    c4 = "Unit IV: Social, Emotional and Moral Development"
    stages = [
        ("Infancy (0–1.5 years)", "குழவிப் பருவம் (0–1.5 வயது)", "Trust vs. Mistrust", "நம்பிக்கை எதிர் அவநம்பிக்கை", "Hope", "நம்பிக்கை (Hope)"),
        ("Early Childhood (1.5–3 years)", "முற்காலக் குழந்தைப் பருவம் (1.5–3 வயது)", "Autonomy vs. Shame and Doubt", "தன்னாட்சி எதிர் வெட்கம் மற்றும் சந்தேகம்", "Will", "மனவுறுதி (Will)"),
        ("Play Age / Preschool (3–5 years)", "விளையாட்டுப் பருவம் (3–5 வயது)", "Initiative vs. Guilt", "முன்முயற்சி எதிர் குற்றவுணர்வு", "Purpose", "நோக்கம் (Purpose)"),
        ("School Age (6–12 years)", "பள்ளிப் பருவம் (6–12 வயது)", "Industry vs. Inferiority", "உழைப்பு எதிர் தாழ்வு மனப்பான்மை", "Competence", "திறமை (Competence)"),
        ("Adolescence (12–18 years)", "குமரப்பருவம் (12–18 வயது)", "Identity vs. Role Confusion", "அடையாளம் எதிர் பாத்திரக் குழப்பம்", "Fidelity", "விசுவாசம் (Fidelity)"),
        ("Young Adulthood (18–40 years)", "இளம் வயது (18–40 வயது)", "Intimacy vs. Isolation", "நெருக்கம் எதிர் தனிமை", "Love", "அன்பு (Love)"),
        ("Middle Adulthood (40–65 years)", "நடுத்தர வயது (40–65 வயது)", "Generativity vs. Stagnation", "உற்பத்தித்திறன் எதிர் தேக்கம்", "Care", "அக்கறை (Care)"),
        ("Late Adulthood (65+ years)", "முதுமைப் பருவம் (65+ வயது)", "Ego Integrity vs. Despair", "அக முழுமை எதிர் விரக்தி", "Wisdom", "ஞானம் (Wisdom)"),
    ]
    items = []
    for i, (age_en, age_ta, crisis_en, crisis_ta, virt_en, virt_ta) in enumerate(stages):
        # Q1: Age -> Crisis
        other_crises = [(stages[j][2], stages[j][3]) for j in range(len(stages)) if j != i]
        d1 = [other_crises[i % len(other_crises)], other_crises[(i + 2) % len(other_crises)], other_crises[(i + 4) % len(other_crises)]]
        items.append(_q(
            u4, c4,
            f"In Erik Erikson's Psychosocial Theory, what is the primary developmental crisis during {age_en}?",
            f"எரிக் எரிக்சனின் உள-சமூகக் கோட்பாட்டில் {age_ta} பருவத்தில் ஏற்படும் முதன்மை வளர்ச்சி நெருக்கடி எது?",
            crisis_en, crisis_ta,
            d1,
            f"During {age_en}, Erikson identified the psychosocial crisis of '{crisis_en}', whose successful resolution builds the virtue of {virt_en}.",
            f"எரிக்சனின் கோட்பாட்டின்படி {age_ta} பருவத்தின் நெருக்கடி '{crisis_ta}' ஆகும்; இதன் வெற்றிகரமான தீர்வு '{virt_ta}' என்ற நற்பண்பை வளர்க்கும்.",
        ))
        # Q2: Crisis -> Virtue
        other_virts = [(stages[j][4], stages[j][5]) for j in range(len(stages)) if j != i]
        d2 = [other_virts[(i + 1) % len(other_virts)], other_virts[(i + 3) % len(other_virts)], other_virts[(i + 5) % len(other_virts)]]
        items.append(_q(
            u4, c4,
            f"According to Erikson, successful resolution of the psychosocial crisis '{crisis_en}' develops which core ego virtue?",
            f"எரிக்சனின் கோட்பாட்டின்படி '{crisis_ta}' என்ற உள-சமூக நெருக்கடியை வெற்றிகரமாகத் தீர்ப்பதால் உருவாகும் அடிப்படை நற்பண்பு எது?",
            virt_en, virt_ta,
            d2,
            f"Successfully resolving '{crisis_en}' during {age_en} fosters the basic strength/virtue of '{virt_en}'.",
            f"'{crisis_ta}' நெருக்கடியை வெற்றிகரமாகக் கடக்கும்போது '{virt_ta}' என்ற அடிப்படை நற்பண்பு உருவாகிறது.",
        ))
    return items


def _gen_piaget_scenarios() -> list[dict]:
    """Unit III: 12 Piaget cognitive stage & milestone scenario questions."""
    u3 = "Unit III"
    c3 = "Unit III: Cognitive Development"
    stage_opts = [
        ("Sensorimotor Stage (0–2 years)", "புலன்-இயக்கப் பருவம் (0–2 வயது)"),
        ("Pre-operational Stage (2–7 years)", "செயலுக்கு முற்பட்ட பருவம் (2–7 வயது)"),
        ("Concrete Operational Stage (7–11 years)", "கண்கூடாகச் சிந்திக்கும் பருவம் (7–11 வயது)"),
        ("Formal Operational Stage (11+ years)", "கருத்தியல் சிந்தனைப் பருவம் (11+ வயது)"),
    ]
    scenarios = [
        (
            "An infant actively pulls a blanket aside to search for a toy that was just hidden beneath it. This child is in which Piagetian stage?",
            "ஒரு குழந்தை போர்வையின் கீழ் மறைத்து வைக்கப்பட்ட பொம்மையைத் தேடிப் போர்வையை விலக்குகிறது. இக்குழந்தை பியாஜேயின் எந்தப் பருவத்தில் உள்ளது?",
            0, "Searching for hidden objects demonstrates Object Permanence, the hallmark of the Sensorimotor stage.",
            "மறைக்கப்பட்ட பொருளைத் தேடுவது பொருள் நிலைத்தன்மையைக் (Object Permanence) காட்டுகிறது; இது புலன்-இயக்கப் பருவத்தின் பண்பு.",
        ),
        (
            "A baby explores the world primarily by sucking, grasping, shaking rattles, and coordinating sensory input with motor actions. This corresponds to:",
            "ஒரு குழந்தை உறிஞ்சுதல், பற்றுதல், கிலுகிலுப்பையை ஆட்டுதல் போன்ற புலன் மற்றும் இயக்கச் செயல்கள் வழியாக உலகை அறிந்துகொள்வது எந்தப் பருவம்?",
            0, "In the Sensorimotor stage (0–2 years), infants construct knowledge through sensory experiences and motor movements.",
            "புலன்-இயக்கப் பருவத்தில் (0-2 வயது) குழந்தைகள் புலன்கள் மற்றும் உடல் இயக்கங்கள் வழியாக உலகை அறிகின்றனர்.",
        ),
        (
            "A 9-month-old infant repeatedly drops a spoon from the highchair just to watch it fall and hear the sound. Piaget places this circular reaction in:",
            "9 மாதக் குழந்தை கரண்டியை மீண்டும் மீண்டும் கீழே போட்டு அது விழுவதையும் சத்தத்தையும் ரசிக்கிறது. பியாஜே இதை எந்தப் பருவத்தில் வைக்கிறார்?",
            0, "Secondary circular reactions (repeating interesting actions on external objects) occur in the Sensorimotor stage.",
            "புறப்பொருட்கள் மீது சுவாரசியமான செயல்களைத் திரும்பச் செய்வது புலன்-இயக்கப் பருவத்தின் பண்பாகும்.",
        ),
        (
            "A 5-year-old believes that water poured from a short wide glass into a tall thin glass now has 'more water'. Which stage is the child in?",
            "5 வயதுக் குழந்தை அகலமான குவளையிலிருந்து உயரமான மெல்லிய குவளைக்கு ஊற்றப்பட்ட நீர் 'அதிகமாகிவிட்டது' என நம்புகிறது. இக்குழந்தை எந்தப் பருவத்தில் உள்ளது?",
            1, "Lack of conservation due to centration (focusing only on height) is typical of the Pre-operational stage (2–7 years).",
            "உயரத்தை மட்டும் கவனிப்பதால் மாறாத்தன்மை (Conservation) புரிதல் இல்லாதது செயலுக்கு முற்பட்ட பருவத்தின் பண்பு.",
        ),
        (
            "When asked what the teacher sitting opposite sees on a model mountain, a 4-year-old describes only their own view (Egocentrism). This marks:",
            "எதிரே அமர்ந்திருக்கும் ஆசிரியருக்கு மலை மாதிரி எப்படித் தெரியும் எனக் கேட்டபோது, 4 வயதுக் குழந்தை தன் பார்வையை மட்டுமே விவரிக்கிறது (தன்மையச் சிந்தனை). இது எந்தப் பருவம்?",
            1, "Egocentrism—inability to adopt another person's visual or mental perspective—characterizes Piaget's Pre-operational stage.",
            "பிறர் பார்வையில் சிந்திக்க முடியாத தன்மையச் சிந்தனை (Egocentrism) செயலுக்கு முற்பட்ட பருவத்தின் முக்கியப் பண்பு.",
        ),
        (
            "A 3-year-old uses a wooden block as a pretend mobile phone and talks to grandmother. This symbolic play begins in:",
            "3 வயதுக் குழந்தை ஒரு மரக்கட்டையைக் கைபேசியாகப் பாவித்து பாட்டியுடன் பேசுவது போல நடிக்கிறது. இத்தகைய குறியீட்டு விளையாட்டு எப்பருவத்தில் தொடங்கும்?",
            1, "Symbolic function (pretend play and rapid language growth) is a hallmark of the Pre-operational stage.",
            "குறியீட்டுச் செயல்பாடு மற்றும் பாவித்து விளையாடுதல் செயலுக்கு முற்பட்ட பருவத்தின் சிறப்பம்சமாகும்.",
        ),
        (
            "An 8-year-old understands that flattening a ball of clay into a pancake does not change the amount of clay. This child has reached:",
            "8 வயதுக் குழந்தை களிமண் உருண்டையைத் தட்டையாக மாற்றினாலும் களிமண்ணின் அளவு மாறாது எனப் புரிந்துகொள்கிறது. இக்குழந்தை அடைந்துள்ள பருவம்:",
            2, "Mastery of Conservation (number, mass, volume) occurs in the Concrete Operational stage (7–11 years).",
            "பொருளின் வடிவம் மாறினாலும் அளவு மாறாது என்ற மாறாத்தன்மைப் புரிதல் கண்கூடாகச் சிந்திக்கும் பருவத்தில் (7-11 வயது) ஏற்படும்.",
        ),
        (
            "A 9-year-old arranges ten sticks neatly from shortest to longest (Seriation) and understands that if A > B and B > C, then A > C (Transitivity). This indicates:",
            "9 வயதுக் குழந்தை பத்துக் குச்சிகளைக் குட்டையிலிருந்து நெட்டையாக வரிசைப்படுத்தி (Seriation), A > B மற்றும் B > C எனில் A > C என அறிகிறது. இது காட்டுவது:",
            2, "Seriation, classification, reversibility, and transitive inference on concrete objects emerge in the Concrete Operational stage.",
            "வரிசைப்படுத்தல், வகைப்படுத்தல் மற்றும் கண்கூடான பொருட்கள் மீதான தர்க்கச் சிந்தனை கண்கூடாகச் சிந்திக்கும் பருவத்தில் வளரும்.",
        ),
        (
            "A Class 4 student recognizes that 5 + 3 = 8 and therefore 8 − 3 = 5, demonstrating mental Reversibility. According to Piaget, this develops in:",
            "4-ஆம் வகுப்பு மாணவர் 5 + 3 = 8 என்பதால் 8 − 3 = 5 எனப் புரிந்துகொண்டு மன மீள்தன்மையைக் (Reversibility) காட்டுகிறார். இது எந்தப் பருவத்தில் வளரும்?",
            2, "Reversibility—mentally reversing an action or operation—is a key achievement of the Concrete Operational stage.",
            "செயலை மனத்தில் தலைகீழாகச் சிந்திக்கும் மீள்தன்மை (Reversibility) கண்கூடாகச் சிந்திக்கும் பருவத்தில் உருவாகிறது.",
        ),
        (
            "A 14-year-old systematically tests one variable at a time in a pendulum experiment to find what affects its period (Hypothetical-Deductive Reasoning). This occurs in:",
            "14 வயது மாணவர் ஊசல் பரிசோதனையில் ஒரு நேரத்தில் ஒரு மாறியை மட்டும் திட்டமிட்டுச் சோதித்து விடையைக் காண்கிறார் (கருதுகோள்-பகுப்பாய்வு சிந்தனை). இது எந்தப் பருவம்?",
            3, "Systematic scientific testing and hypothetical-deductive reasoning emerge in the Formal Operational stage (11+ years).",
            "கருதுகோள் உருவாக்கி அறிவியல் பூர்வமாகச் சோதிக்கும் திறன் கருத்தியல் சிந்தனைப் பருவத்தில் (11+ வயது) உருவாகிறது.",
        ),
        (
            "An adolescent debates abstract philosophical concepts like 'justice', 'democracy', and 'freedom' without needing physical objects. Piaget classifies this under:",
            "ஒரு குமரப்பருவ மாணவர் நேரடிப் பொருட்கள் இன்றி 'நீதி', 'ஜனநாயகம்', 'சுதந்திரம்' போன்ற நுண் கருத்துகளைப் பற்றி விவாதிக்கிறார். பியாஜே இதை எந்தப் பருவத்தில் சேர்க்கிறார்?",
            3, "Abstract, propositional, and idealistic thinking about non-tangible concepts characterizes the Formal Operational stage.",
            "கண்ணால் காண முடியாத நுண் கருத்துகள் குறித்துத் தர்க்கரீதியாகச் சிந்திப்பது கருத்தியல் சிந்தனைப் பருவத்தின் பண்பாகும்.",
        ),
        (
            "A Class 9 student solves algebraic equations with unknown variables x and y and reasons about 'what if' counterfactual scenarios. This requires:",
            "9-ஆம் வகுப்பு மாணவர் x மற்றும் y என்ற தெரியாத மாறிகளைக் கொண்ட இயற்கணிதச் சமன்பாடுகளைத் தீர்த்து 'அப்படி இருந்தால் என்ன?' எனச் சிந்திக்கிறார். இதற்குத் தேவை:",
            3, "Manipulating abstract symbols and counterfactual possibilities is a defining capability of Formal Operational thought.",
            "இயற்கணிதக் குறியீடுகளைக் கையாளுதல் மற்றும் சாத்தியக்கூறுகளை ஆராய்தல் கருத்தியல் சிந்தனைப் பருவத்தின் திறமையாகும்.",
        ),
    ]
    items = []
    for q_en, q_ta, ans_idx, exp_en, exp_ta in scenarios:
        corr = stage_opts[ans_idx]
        dists = [stage_opts[j] for j in range(4) if j != ans_idx]
        items.append(_q(u3, c3, q_en, q_ta, corr[0], corr[1], dists, exp_en, exp_ta))
    return items


def _gen_kohlberg_stages() -> list[dict]:
    """Unit IV: 12 Kohlberg moral development stage/level scenario questions."""
    u4 = "Unit IV"
    c4 = "Unit IV: Social, Emotional and Moral Development"
    stages = [
        ("Stage 1: Obedience and Punishment Orientation", "நிலை 1: கீழ்ப்படிதல் மற்றும் தண்டனைத் தவிர்ப்பு"),
        ("Stage 2: Instrumental Purpose / Individualism & Exchange", "நிலை 2: சுயநலம் மற்றும் பரஸ்பரப் பரிமாற்றம்"),
        ("Stage 3: Good Boy–Nice Girl (Interpersonal Accord)", "நிலை 3: நல்ல பையன்–நல்ல பெண் (பிறர் பாராட்டு)"),
        ("Stage 4: Law and Order Orientation", "நிலை 4: சட்டம் மற்றும் ஒழுங்கு நிலை"),
        ("Stage 5: Social Contract Orientation", "நிலை 5: சமூக ஒப்பந்த நிலை"),
        ("Stage 6: Universal Ethical Principles", "நிலை 6: உலகளாவிய அறநெறிக் கோட்பாடுகள்"),
    ]
    scenarios = [
        (
            "A child says, 'Heinz should not steal the medicine because he will be caught and put in jail.' This reflects Kohlberg's:",
            "ஒரு குழந்தை 'ஹெய்ன்ஸ் மருந்தைத் திருடக் கூடாது, இல்லையெனில் போலீஸ் பிடித்துச் சிறையில் போடும்' என்கிறது. இது கோல்பர்க்கின் எந்த நிலை?",
            0, "Judging morality solely by avoiding punishment is Stage 1 (Pre-conventional level).",
            "தண்டனையைத் தவிர்ப்பதற்காக மட்டுமே விதியைப் பின்பற்றுவது நிலை 1 (மரபுக்கு முற்பட்ட மட்டம்).",
        ),
        (
            "A student avoids cheating in an exam solely because she fears getting scolded and punished by the principal. This exemplifies:",
            "தலைமையாசிரியர் திட்டுவார், தண்டிப்பார் என்ற பயத்தால் மட்டுமே மாணவி தேர்வில் காப்பி அடிக்காமல் இருப்பது எதற்கு எடுத்துக்காட்டு?",
            0, "Moral compliance motivated purely by fear of punishment belongs to Stage 1.",
            "தண்டனை பயத்தால் மட்டுமே நேர்மையாக நடப்பது கோல்பர்க்கின் நிலை 1 ஆகும்.",
        ),
        (
            "A boy says, 'I will share my lunch with you today only if you let me play with your cricket bat tomorrow.' This illustrates:",
            "ஒரு சிறுவன் 'நாளை உன் கிரிக்கெட் மட்டையைத் தந்தால் மட்டுமே இன்று என் மதிய உணவைப் பகிர்வேன்' என்கிறான். இது காட்டுவது:",
            1, "'Tit-for-tat' instrumental exchange focused on personal benefit is Stage 2 (Pre-conventional level).",
            "தனக்குக் கிடைக்கும் ஆதாயத்திற்காகப் பண்டமாற்றுப் போல நடந்துகொள்வது நிலை 2 ஆகும்.",
        ),
        (
            "In the Heinz dilemma, someone argues 'Heinz should steal the drug because he needs his wife to cook and care for him.' This represents:",
            "'தன் மனைவி தனக்குத் தேவை என்பதால் ஹெய்ன்ஸ் மருந்தைத் திருடலாம்' என்ற வாதம் கோல்பர்க்கின் எந்த நிலையைக் குறிக்கிறது?",
            1, "Evaluating right and wrong by how it serves one's own needs is Stage 2 (Instrumental Purpose).",
            "தன் சுய தேவைகளை நிறைவேற்றும் அடிப்படையில் சரி-தவறு முடிவு செய்வது நிலை 2.",
        ),
        (
            "A student returns a lost wallet primarily so that teachers and classmates will praise him as a 'good and honest boy'. This reflects:",
            "ஆசிரியர்களும் சக மாணவர்களும் தன்னை 'நல்ல நேர்மையான பையன்' எனப் பாராட்டுவார்கள் என்பதற்காகப் பணப்பையைத் திருப்பித் தருவது:",
            2, "Seeking social approval and maintaining good interpersonal image is Stage 3 (Conventional level).",
            "பிறரின் பாராட்டையும் நல்ல பெயரையும் பெற நன்னடத்தையுடன் இருப்பது நிலை 3 (மரபுசார் மட்டம்).",
        ),
        (
            "A teenager says, 'Heinz should steal the medicine because a loving, devoted husband is expected by family to save his wife.' This is:",
            "'அன்பான கணவன் மனைவியைக் காப்பாற்ற வேண்டும் எனக் குடும்பம் எதிர்பார்ப்பதால் ஹெய்ன்ஸ் திருடலாம்' என்ற கூற்று எந்த நிலை?",
            2, "Conforming to socially expected roles (good husband/good child) defines Stage 3.",
            "சமூக மற்றும் குடும்ப எதிர்பார்ப்புகளுக்கு ஏற்ப நல்ல பாத்திரம் ஏற்க நினைப்பது நிலை 3.",
        ),
        (
            "A citizen argues, 'Even if the druggist is greedy, Heinz must not steal because if everyone breaks the law, society will collapse.' This reflects:",
            "'மருந்துக்காரர் பேராசைக்காரராக இருந்தாலும் சட்டம் மீறப்பட்டால் சமூகம் சீர்குலையும் என்பதால் ஹெய்ன்ஸ் திருடக் கூடாது' என்ற வாதம்:",
            3, "Upholding laws, duty, and social order as absolute obligations characterizes Stage 4 (Conventional level).",
            "சட்டத்தையும் சமூக ஒழுங்கையும் காப்பதே முதன்மைக் கடமை எனக் கருதுவது நிலை 4 ஆகும்.",
        ),
        (
            "A driver stops at a red traffic signal at 2 AM on an empty road strictly because 'rules are rules and must be obeyed to maintain order'. This is:",
            "அதிகாலை 2 மணிக்கு ஆள் நடமாட்டமில்லாத சாலையிலும் 'சட்டத்தை மதித்தே ஆக வேண்டும்' எனச் சிவப்பு விளக்கில் நிற்பது:",
            3, "Strict adherence to established rules and authority to preserve social order is Stage 4.",
            "சமூக ஒழுங்கைப் பேண விதிகளைக் கண்டிப்பாகக் கடைப்பிடிப்பது நிலை 4 (சட்டம் மற்றும் ஒழுங்கு).",
        ),
        (
            "Someone argues, 'Laws exist to protect people's rights; if a law fails to protect human life, society should democratically change the law.' This represents:",
            "'மக்களின் உரிமைகளைக் காக்கவே சட்டங்கள் உள்ளன; அவை மனித உயிரைக் காக்கத் தவறினால் ஜனநாயக முறையில் சட்டத்தை மாற்ற வேண்டும்' என்ற சிந்தனை:",
            4, "Viewing laws as flexible social agreements that should serve the greatest good and human rights is Stage 5 (Post-conventional level).",
            "சட்டங்கள் சமூக ஒப்பந்தங்கள், மக்கள் நலனுக்கு ஏற்ப மாற்றப்படலாம் என்ற பார்வை நிலை 5 (மரபுக்கு அப்பாற்பட்ட மட்டம்).",
        ),
        (
            "A student participates in a peaceful petition to reform an unfair school policy, recognizing that rules should reflect mutual democratic agreement. This is:",
            "நியாயமற்ற பள்ளி விதியை மாற்ற அமைதியான மனு மூலம் ஜனநாயகத் தீர்வை நாடும் மாணவரின் ஒழுக்க நிலை:",
            4, "Respecting democratic processes and revising unfair rules through social contract illustrates Stage 5.",
            "பரஸ்பர ஜனநாயக ஒப்பந்தத்தின் அடிப்படையில் விதிகளைச் சீர்திருத்த முயல்வது நிலை 5.",
        ),
        (
            "A person says, 'Heinz must steal the drug because the universal sanctity of human life supersedes property laws, regardless of legal penalty.' This reflects:",
            "'சட்டத் தண்டனை எதுவானாலும் மனித உயிரின் புனிதம் சொத்துரிமைச் சட்டத்தை விட மேலானது என்பதால் ஹெய்ன்ஸ் மருந்தை எடுக்க வேண்டும்' என்ற நிலை:",
            5, "Acting according to self-chosen universal principles of justice, human dignity, and conscience is Stage 6 (Post-conventional level).",
            "சட்டத்தை விட மேலான உலகளாவிய அறநெறி மற்றும் மனித உயிர் மதிப்பின்படி செயல்படுவது நிலை 6 ஆகும்.",
        ),
        (
            "Historical figures like Mahatma Gandhi and Martin Luther King Jr., who practiced non-violent civil disobedience for universal human dignity, exemplify:",
            "உலகளாவிய மனித கண்ணியத்திற்காக அகிம்சை வழியில் சட்டமறுப்புப் போராட்டம் நடத்திய மகாத்மா காந்தி மற்றும் மார்ட்டின் லூதர் கிங் ஆகியோர் எந்த நிலைக்கு எடுத்துக்காட்டு?",
            5, "Stage 6 represents commitment to universal ethical principles of justice and equality even when they conflict with unjust laws.",
            "நியாயமற்ற சட்டங்களை விட உலகளாவிய அறநெறிக்கும் மனித சமத்துவத்திற்கும் முன்னுரிமை அளிப்பது கோல்பர்க்கின் 6-ஆம் நிலை ஆகும்.",
        ),
    ]
    items = []
    for idx, (q_en, q_ta, ans_idx, exp_en, exp_ta) in enumerate(scenarios):
        corr = stages[ans_idx]
        others = [stages[j] for j in range(len(stages)) if j != ans_idx]
        dists = [others[idx % len(others)], others[(idx + 2) % len(others)], others[(idx + 4) % len(others)]]
        items.append(_q(u4, c4, q_en, q_ta, corr[0], corr[1], dists, exp_en, exp_ta))
    return items


def _gen_defense_mechanisms() -> list[dict]:
    """Unit VIII: 14 Freud ego defense mechanism scenario questions."""
    u8 = "Unit VIII"
    c8 = "Unit VIII: Personality and Assessment"
    mechs = [
        ("Rationalization", "காரணம் கற்பித்தல் (Rationalization)"),
        ("Projection", "புறத்தேற்றுதல் (Projection)"),
        ("Displacement", "இடமாற்றம் (Displacement)"),
        ("Sublimation", "மடைமாற்றம் (Sublimation)"),
        ("Regression", "பின்னடைவு (Regression)"),
        ("Repression", "அடக்குதல் (Repression)"),
        ("Reaction Formation", "எதிர்வினை உருவாக்கம் (Reaction Formation)"),
        ("Compensation", "ஈடுசெய்தல் (Compensation)"),
        ("Denial", "மறுத்தல் (Denial)"),
        ("Daydreaming (Fantasy)", "பகற்கனவு (Fantasy)"),
        ("Identification", "ஒன்றிணைத்தல் (Identification)"),
        ("Intellectualization", "அறிவுமயமாக்கல் (Intellectualization)"),
    ]
    scenarios = [
        ("A student who fails a competitive exam claims, 'I didn't really want that job anyway; it is boring.' This 'sour grapes' excuse is:", "போட்டித் தேர்வில் தோல்வியடைந்த மாணவர் 'எனக்கு அந்த வேலையே பிடிக்கவில்லை, அது சலிப்பானது' எனக் கூறுவது எந்தத் தற்காப்பு நடத்தை?", 0),
        ("A learner blames a bad test score on 'the question paper being unfair' rather than admitting lack of preparation. This is:", "படிக்காததை ஒப்புக்கொள்ளாமல் 'வினாத்தாள் கடினமாக இருந்தது' எனக் காரணம் சொல்வது:", 0),
        ("An dishonest student who often cheats accuses all his classmates of being cheaters. This defense mechanism is:", "தவறு செய்யும் மாணவர் தன் சக மாணவர்கள் அனைவரையும் ஏமாற்றுக்காரர்கள் எனக் குற்றம் சாட்டுவது:", 1),
        ("A teacher who secretly dislikes a colleague insists that 'that colleague hates me for no reason'. This illustrates:", "சக ஆசிரியரைத் தனக்குப் பிடிக்காத நிலையில் 'அவர்தான் என்னை வெறுக்கிறார்' என நினைப்பது:", 1),
        ("Scolded by the school principal, a frustrated teacher goes home and shouts angrily at her own children. This is:", "தலைமையாசிரியரால் திட்டப்பட்ட ஆசிரியர் வீட்டிற்குச் சென்று தன் குழந்தைகள் மீது கோபத்தைக் கொட்டுவது:", 2),
        ("Angry at losing a match to a stronger opponent, a boy kicks a classroom chair in frustration. This demonstrates:", "வலிமையான எதிரியிடம் தோற்ற கோபத்தில் வகுப்பறை நாற்காலியை எட்டி உதைப்பது:", 2),
        ("An aggressive adolescent channels his intense hostility into becoming a disciplined champion boxer. This socially constructive mechanism is:", "அதிகக் கோபமும் ஆக்ரோஷமும் கொண்ட குமரப்பருவ மாணவர் அதைக் குத்துச்சண்டை விளையாட்டில் திறமையாகப் பயன்படுத்துவது:", 3),
        ("A person experiencing deep emotional grief channels those feelings into composing moving poetry and music. This exemplifies:", "ஆழ்ந்த மனத்துயரத்தை அழகிய கவிதை மற்றும் இசையாக வெளிப்படுத்தும் ஆக்கப்பூர்வத் தற்காப்பு நடத்தை:", 3),
        ("After the birth of a new baby sister, a toilet-trained 5-year-old suddenly starts bedwetting and thumb-sucking again. This is:", "புதிய தங்கை பிறந்த பிறகு 5 வயதுக் குழந்தை மீண்டும் விரல் சூப்புவதும் படுக்கையில் சிறுநீர் கழிப்பதும்:", 4),
        ("An adult throws a childish temper tantrum and stomps his feet when stuck in traffic. This retreat to an earlier stage is:", "போக்குவரத்து நெரிசலில் சிக்கிய பெரியவர் சிறு குழந்தையைப் போல காலை உதைத்து அழுவது:", 4),
        ("A victim of a terrifying childhood accident completely forgets the traumatic event unconsciously to avoid anxiety. This is:", "சிறுவயதில் நடந்த பயங்கர விபத்தை ஆழ்மனத்தில் அறியாமலேயே முற்றிலும் மறந்துவிடுவது:", 5),
        ("A person who harbors deep hostility toward a rival treats that rival with exaggerated sweetness and affection. This is:", "ஒருவர் மீது உள்ளூர மிகுந்த வெறுப்பு கொண்டிருந்தும் வெளிப்படையாக மிகைப்படுத்தப்பட்ட அன்பைக் காட்டுவது:", 6),
        ("A physically frail student who cannot excel in sports works extra hard to become the school's top academic scholar and debater. This is:", "விளையாட்டில் சிறந்து விளங்க முடியாத மாணவர் கல்வியிலும் பேச்சுப்போட்டியிலும் முதலிடம் பெற்று தன் குறையை நிறைவு செய்வது:", 7),
        ("Despite receiving a clear medical diagnosis of a serious illness, a patient insists 'the lab report must be wrong; I am completely healthy.' This is:", "தீவிர நோய் இருப்பதை மருத்துவ அறிக்கை உறுதி செய்தும் 'அறிக்கை தவறானது, நான் நலமாக இருக்கிறேன்' என நம்ப மறுப்பது:", 8),
    ]
    items = []
    for idx, (q_en, q_ta, ans_idx) in enumerate(scenarios):
        corr = mechs[ans_idx]
        others = [mechs[j] for j in range(len(mechs)) if j != ans_idx]
        dists = [others[idx % len(others)], others[(idx + 3) % len(others)], others[(idx + 6) % len(others)]]
        items.append(_q(
            u8, c8, q_en, q_ta, corr[0], corr[1], dists,
            f"This scenario illustrates '{corr[0]}', a Freudian ego defense mechanism used to protect the self from anxiety.",
            f"இச்சூழல் மனப் பதற்றத்திலிருந்து அகத்தைப் பாதுகாக்கப் பயன்படும் '{corr[1]}' என்ற தற்காப்பு நடத்தையை விளக்குகிறது.",
        ))
    return items


def _gen_learning_disabilities() -> list[dict]:
    """Unit IX: 12 Learning Disabilities & Special Needs symptom-to-disorder MCQs."""
    u9 = "Unit IX"
    c9 = "Unit IX: Mental Health and Hygiene"
    disorders = [
        ("Dyslexia", "டிஸ்லெக்ஸியா (வாசிப்புக் குறைபாடு)"),
        ("Dysgraphia", "டிஸ்கிராஃபியா (எழுத்துக் குறைபாடு)"),
        ("Dyscalculia", "டிஸ்கால்குலியா (கணிதக் குறைபாடு)"),
        ("Dyspraxia", "டிஸ்பிராக்ஸியா (இயக்க ஒருங்கிணைப்புக் குறைபாடு)"),
        ("Aphasia / Dysphasia", "அஃபேசியா (மொழி மற்றும் பேச்சுப் புரிதல் குறைபாடு)"),
        ("ADHD (Attention Deficit Hyperactivity Disorder)", "ADHD (கவனக் குறைவு மற்றும் அதீதச் சுறுசுறுப்புக் குறைபாடு)"),
        ("Autism Spectrum Disorder (ASD)", "ஆட்டிசம் (மதியிறுக்கக் குறைபாடு)"),
        ("Auditory Processing Disorder", "கேட்டல் செயலாக்கக் குறைபாடு"),
    ]
    cases = [
        ("A bright Class 6 student frequently reverses letters like 'b' and 'd', reads 'was' as 'saw', and struggles with phonological decoding. This indicates:", "அறிவுக்கூர்மையுள்ள 6-ஆம் வகுப்பு மாணவர் 'b'-ஐ 'd' எனவும் 'was'-ஐ 'saw' எனவும் மாற்றிப் படிப்பது எதைக் குறிக்கிறது?", 0),
        ("A child understands stories well when read aloud to him but reads very slowly with frequent omissions and substitutions of words. This is characteristic of:", "பிறர் வாசித்துக் காட்டும்போது நன்கு புரிந்துகொள்ளும் குழந்தை தானே வாசிக்கும்போது சொற்களைத் தவறவிட்டு மெதுவாக வாசிப்பது எதன் அறிகுறி?", 0),
        ("A student has extremely illegible handwriting, inconsistent letter spacing, awkward pencil grip, and struggles to organize thoughts on paper. This points to:", "தெளிவற்ற கையெழுத்து, சீரற்ற எழுத்து இடைவெளி, பென்சில் பிடிப்பதில் சிரமம் மற்றும் எழுத்தில் கருத்துகளைத் தொகுக்கத் திணறுவது:", 1),
        ("A learner spells words correctly orally but makes frequent spelling, punctuation, and motor-writing errors when copying from the blackboard. This indicates:", "வாய்மொழியாகச் சரியாக எழுத்துக்கூட்டும் மாணவர் கரும்பலகையிலிருந்து பார்த்து எழுதும்போது அதிக எழுத்துப்பிழைகளும் வடிவப் பிழைகளும் செய்வது:", 1),
        ("A student has severe difficulty understanding number sense, place value, telling time on an analog clock, and performing basic arithmetic calculations. This is:", "எண் மதிப்பு, இடமதிப்பு, கடிகார நேரம் பார்த்தல் மற்றும் அடிப்படைக் கணக்குகள் போடுவதில் கடுமையான சிரமம் ஏற்படுவது:", 2),
        ("A learner confuses mathematical symbols (+, −, ×, ÷) and cannot estimate quantities or remember multiplication tables despite average intelligence. This suggests:", "சராசரி நுண்ணறிவு இருந்தும் கணிதக் குறியீடுகளை (+, −, ×, ÷) குழப்பிக்கொண்டு வாய்ப்பாடுகளை நினைவில் வைக்கத் திணறுவது:", 2),
        ("A child struggles with fine and gross motor coordination—tying shoelaces, using scissors, catching a ball, and maintaining balance. This is known as:", "காலணி நாடா கட்டுதல், கத்தரிக்கோல் பயன்படுத்துதல், பந்து பிடித்தல் போன்ற நுண் மற்றும் பெரு இயக்க ஒருங்கிணைப்பில் சிரமப்படுவது:", 3),
        ("A student has difficulty comprehending spoken language and expressing coherent sentences due to a language-processing impairment. This is called:", "பேச்சு மொழியைப் புரிந்துகொள்வதிலும் தெளிவான வாக்கியங்களாகப் பேசுவதிலும் ஏற்படும் மொழிச் செயலாக்கக் குறைபாடு:", 4),
        ("A student constantly fidgets in his seat, blurts out answers before questions finish, cannot sustain attention on tasks, and acts impulsively. This indicates:", "இருக்கையில் அமைதியாக அமராமல் அசைந்துகொண்டே இருப்பது, கேள்வி முடிவதற்குள் பதில் சொல்வது மற்றும் கவனத்தை நிலைநிறுத்த முடியாமை:", 5),
        ("Which neurodevelopmental condition is characterized by persistent inattention, hyperactivity, and impulsivity that interfere with classroom learning?", "தொடர்ச்சியான கவனமின்மை, அதீதச் சுறுசுறுப்பு மற்றும் அவசரத் தன்மை ஆகியவற்றால் வகுப்பறைக் கற்றல் பாதிக்கப்படும் நிலை எது?", 5),
        ("A child avoids eye contact, shows repetitive hand-flapping behaviours, prefers strict routines, and has marked difficulty with social communication. This characterizes:", "கண் தொடர்பைத் தவிர்த்தல், ஒரே செயலைத் திரும்பச் செய்தல், மாற்றத்தை விரும்பாமை மற்றும் சமூகத் தொடர்பில் சிரமப்படுவது எதன் பண்பு?", 6),
        ("A student with normal hearing ability struggles to distinguish similar-sounding words in a noisy classroom and frequently asks teachers to repeat verbal instructions. This points to:", "சாதாரண செவித்திறன் இருந்தும் சத்தமான வகுப்பறையில் ஒத்த ஒலி கொண்ட சொற்களைப் பிரித்தறிய முடியாமல் வழிமுறைகளைத் திரும்பக் கேட்பது:", 7),
    ]
    items = []
    for idx, (q_en, q_ta, ans_idx) in enumerate(cases):
        corr = disorders[ans_idx]
        others = [disorders[j] for j in range(len(disorders)) if j != ans_idx]
        dists = [others[idx % len(others)], others[(idx + 2) % len(others)], others[(idx + 4) % len(others)]]
        items.append(_q(
            u9, c9, q_en, q_ta, corr[0], corr[1], dists,
            f"These symptoms are classic clinical indicators of {corr[0]}, requiring targeted classroom accommodations.",
            f"இந்த அறிகுறிகள் '{corr[1]}' என்பதற்கான முக்கிய அடையாளங்கள் ஆகும்; இதற்கு ஏற்ற வகுப்பறை ஆதரவு தேவை.",
        ))
    return items


def _gen_psychologists_and_theories() -> list[dict]:
    """Units I-X: 30 structured Psychologist -> Theory / Book / Contribution MCQs."""
    # (unit_key, chapter, prompt_en, prompt_ta, ans_en, ans_ta, dists, exp_en, exp_ta)
    entries = [
        ("Unit I", "Unit I: Nature of Educational Psychology",
         "Who authored the classic book 'The Interpretation of Dreams' (1900) and founded Psychoanalysis?",
         "'The Interpretation of Dreams' (1900) என்ற புகழ்பெற்ற நூலை எழுதி உளப்பகுப்பாய்வுக் கோட்பாட்டைத் தோற்றுவித்தவர் யார்?",
         "Sigmund Freud", "சிக்மண்ட் பிராய்ட்",
         [("Carl Jung", "கார்ல் யுங்"), ("Alfred Adler", "ஆல்ஃபிரட் ஆட்லர்"), ("Erik Erikson", "எரிக் எரிக்சன்")]),
        ("Unit I", "Unit I: Nature of Educational Psychology",
         "Who coined the term 'Individual Psychology' and introduced the concept of 'Inferiority Complex'?",
         "'தனிநபர் உளவியல்' (Individual Psychology) மற்றும் 'தாழ்வு மனப்பான்மை' (Inferiority Complex) என்ற கருத்துகளை அறிமுகப்படுத்தியவர் யார்?",
         "Alfred Adler", "ஆல்ஃபிரட் ஆட்லர்",
         [("Sigmund Freud", "சிக்மண்ட் பிராய்ட்"), ("Carl Rogers", "கார்ல் ரோஜர்ஸ்"), ("Gordon Allport", "கோர்டன் ஆல்போர்ட்")]),
        ("Unit I", "Unit I: Nature of Educational Psychology",
         "Who founded 'Analytical Psychology' and introduced the concept of the 'Collective Unconscious' and archetypes?",
         "'பகுப்பாய்வு உளவியலை' (Analytical Psychology) நிறுவி 'கூட்டு நனவிலி மனம்' (Collective Unconscious) என்ற கருத்தை முன்வைத்தவர் யார்?",
         "Carl Gustav Jung", "கார்ல் குஸ்டாவ் யுங்",
         [("Sigmund Freud", "சிக்மண்ட் பிராய்ட்"), ("Wilhelm Wundt", "வில்ஹெல்ம் வுண்ட்"), ("Kurt Lewin", "கர்ட் லெவின்")]),
        ("Unit I", "Unit I: Nature of Educational Psychology",
         "Who is credited with establishing the first psychological clinic in 1896 and founding Clinical Psychology?",
         "1896-இல் முதல் உளவியல் மருத்துவமனையை நிறுவி மருத்துவ உளவியலுக்கு (Clinical Psychology) அடித்தளமிட்டவர் யார்?",
         "Lightner Witmer", "லைட்னர் விட்மர்",
         [("Wilhelm Wundt", "வில்ஹெல்ம் வுண்ட்"), ("William James", "வில்லியம் ஜேம்ஸ்"), ("John Dewey", "ஜான் டூயி")]),
        ("Unit I", "Unit I: Nature of Educational Psychology",
         "Who advocated 'Learning by Doing' and founded the Progressive Education movement in the United States?",
         "'செய்து கற்றல்' (Learning by Doing) முறையை வலியுறுத்தி முற்போக்குக் கல்வி இயக்கத்தைத் தொடங்கியவர் யார்?",
         "John Dewey", "ஜான் டூயி",
         [("E.L. Thorndike", "இ.எல். தார்ண்டைக்"), ("B.F. Skinner", "பி.எஃப். ஸ்கின்னர்"), ("J.B. Watson", "ஜே.பி. வாட்சன்")]),
        ("Unit II", "Unit II: Human Growth and Development",
         "Who pioneered the study of 'Individual Differences' and eugenics, authoring 'Hereditary Genius' (1869)?",
         "'தனியாள் வேற்றுமை' ஆய்வின் முன்னோடியாகவும் 'Hereditary Genius' (1869) நூலின் ஆசிரியராகவும் விளங்கியவர் யார்?",
         "Sir Francis Galton", "சர் ஃபிரான்சிஸ் கால்டன்",
         [("Alfred Binet", "ஆல்ஃபிரட் பினே"), ("Charles Darwin", "சார்லஸ் டார்வின்"), ("Gregor Mendel", "கிரிகோர் மெண்டல்")]),
        ("Unit II", "Unit II: Human Growth and Development",
         "Who proposed the 'Language Acquisition Device' (LAD), arguing humans have an innate biological capacity for language?",
         "மனிதர்களுக்கு மொழி கற்கும் உள்ளார்ந்த உயிரியல் திறன் உள்ளது எனக் கூறி 'மொழி கையகப்படுத்தல் கருவி' (LAD) கோட்பாட்டை முன்வைத்தவர் யார்?",
         "Noam Chomsky", "நோம் சாம்ஸ்கி",
         [("B.F. Skinner", "பி.எஃப். ஸ்கின்னர்"), ("Jean Piaget", "ஜீன் பியாஜே"), ("Lev Vygotsky", "லெவ் வைகாட்ஸ்கி")]),
        ("Unit II", "Unit II: Human Growth and Development",
         "Who conducted the famous 'Monkey Wire-Mother and Cloth-Mother' experiments demonstrating the vital role of contact comfort in infant development?",
         "குழந்தை வளர்ச்சியில் அன்பான தொடுதல் உணர்வின் முக்கியத்துவத்தைக் கம்பி-தாய் மற்றும் துணி-தாய் குரங்கு பரிசோதனை மூலம் நிறுவியவர் யார்?",
         "Harry Harlow", "ஹாரி ஹார்லோ",
         [("John Bowlby", "ஜான் பவுல்பி"), ("Konrad Lorenz", "கான்ராட் லாரன்ஸ்"), ("Arnold Gesell", "அர்னால்ட் கெசல்")]),
        ("Unit II", "Unit II: Human Growth and Development",
         "Who studied 'Imprinting' in newly hatched goslings, demonstrating the existence of critical periods in early development?",
         "புதிதாகப் பொரித்த வாத்துக் குஞ்சுகளில் 'பதியமிடல்' (Imprinting) ஆய்வை நடத்தி வளர்ச்சியின் முக்கியக் காலகட்டங்களை நிறுவியவர் யார்?",
         "Konrad Lorenz", "கான்ராட் லாரன்ஸ்",
         [("Harry Harlow", "ஹாரி ஹார்லோ"), ("Ivan Pavlov", "இவான் பாவ்லோவ்"), ("G. Stanley Hall", "ஜி. ஸ்டான்லி ஹால்")]),
        ("Unit III", "Unit III: Cognitive Development",
         "Who authored 'The Process of Education' (1960) and introduced the concept of the 'Spiral Curriculum'?",
         "'The Process of Education' (1960) நூலை எழுதி 'சுருள் பாடத்திட்டம்' (Spiral Curriculum) என்ற கருத்தை அறிமுகப்படுத்தியவர் யார்?",
         "Jerome Bruner", "ஜெரோம் புரூனர்",
         [("Jean Piaget", "ஜீன் பியாஜே"), ("David Ausubel", "டேவிட் ஆசுபெல்"), ("Robert Gagne", "ராபர்ட் காக்னே")]),
        ("Unit III", "Unit III: Cognitive Development",
         "Who proposed the 'Multi-Store Model of Memory' (Sensory Register, Short-Term Memory, Long-Term Memory) in 1968?",
         "1968-இல் புலன் நினைவு, குறுகிய கால நினைவு, நீண்ட கால நினைவு ஆகியவற்றைக் கொண்ட 'பல்களஞ்சிய நினைவு மாதிரியை' முன்வைத்தவர்கள் யார்?",
         "Atkinson and Shiffrin", "அட்கின்சன் மற்றும் ஷிஃப்ரின்",
         [("Craik and Lockhart", "கிரைக் மற்றும் லாக்ஹார்ட்"), ("Baddeley and Hitch", "பேட்லி மற்றும் ஹிட்ச்"), ("Pavlov and Skinner", "பாவ்லோவ் மற்றும் ஸ்கின்னர்")]),
        ("Unit III", "Unit III: Cognitive Development",
         "Who proposed the 'Levels of Processing' model of memory, emphasizing that deep semantic processing improves retention?",
         "ஆழமான பொருள்சார் செயலாக்கம் நினைவை மேம்படுத்தும் என்ற 'செயலாக்க நிலைகள்' (Levels of Processing) நினைவு மாதிரியை முன்வைத்தவர்கள் யார்?",
         "Craik and Lockhart", "கிரைக் மற்றும் லாக்ஹார்ட்",
         [("Atkinson and Shiffrin", "அட்கின்சன் மற்றும் ஷிஃப்ரின்"), ("Hermann Ebbinghaus", "ஹெர்மன் எப்பிங்காஸ்"), ("George Miller", "ஜார்ஜ் மில்லர்")]),
        ("Unit III", "Unit III: Cognitive Development",
         "Who introduced the concept of 'Private Speech' as a tool children use for self-regulation and cognitive guidance?",
         "குழந்தைகள் தங்களைத் தாங்களே வழிநடத்திக்கொள்ளப் பயன்படுத்தும் 'தனிப்பேச்சு' (Private Speech) என்ற கருத்தை முன்வைத்தவர் யார்?",
         "Lev Vygotsky", "லெவ் வைகாட்ஸ்கி",
         [("Jean Piaget", "ஜீன் பியாஜே"), ("Noam Chomsky", "நோம் சாம்ஸ்கி"), ("Jerome Bruner", "ஜெரோம் புரூனர்")]),
        ("Unit IV", "Unit IV: Social, Emotional and Moral Development",
         "Who developed the 'Strange Situation' laboratory procedure to classify infant attachment into Secure, Avoidant, and Ambivalent types?",
         "குழந்தைகளின் பிணைப்பைப் பாதுகாப்பான, தவிர்க்கும் மற்றும் இருமனப் பிணைப்பு என வகைப்படுத்த 'Strange Situation' ஆய்வை உருவாக்கியவர் யார்?",
         "Mary Ainsworth", "மேரி எயின்ஸ்வொர்த்",
         [("Carol Gilligan", "கரோல் கில்லிகன்"), ("John Bowlby", "ஜான் பவுல்பி"), ("Diana Baumrind", "டயானா பாம்ரிண்ட்")]),
        ("Unit IV", "Unit IV: Social, Emotional and Moral Development",
         "Who classified parenting styles into Authoritative, Authoritarian, Permissive, and Uninvolved?",
         "பெற்றோர் வளர்ப்புப் பாணிகளை அதிகாரபூர்வ (Authoritative), சர்வாதிகார, அனுமதிக்கும் மற்றும் ஈடுபாடற்ற என வகைப்படுத்தியவர் யார்?",
         "Diana Baumrind", "டயானா பாம்ரிண்ட்",
         [("Mary Ainsworth", "மேரி எயின்ஸ்வொர்த்"), ("Carol Gilligan", "கரோல் கில்லிகன்"), ("Karen Horney", "கரேன் ஹார்னி")]),
        ("Unit IV", "Unit IV: Social, Emotional and Moral Development",
         "Who proposed the 'Two-Factor Theory of Emotion' stating that emotion equals physiological arousal plus cognitive labeling?",
         "மனவெழுச்சி என்பது உடலியல் கிளர்ச்சி மற்றும் அறிவுசார் பெயரிடுதல் ஆகியவற்றின் இணைப்பு என்ற 'இரு-காரணி மனவெழுச்சிக் கோட்பாட்டை' முன்வைத்தவர்கள் யார்?",
         "Schachter and Singer", "ஷாக்டர் மற்றும் சிங்கர்",
         [("James and Lange", "ஜேம்ஸ் மற்றும் லாங்கே"), ("Cannon and Bard", "கேனன் மற்றும் பார்ட்"), ("Salovey and Mayer", "சாலோவி மற்றும் மேயர்")]),
        ("Unit V", "Unit V: Learning",
         "Who formulated the 'Drive Reduction Theory' of learning and motivation?",
         "கற்றல் மற்றும் ஊக்கத்திற்கான 'உந்துதல் குறைப்புக் கோட்பாட்டை' (Drive Reduction Theory) உருவாக்கியவர் யார்?",
         "Clark L. Hull", "கிளார்க் எல். ஹல்",
         [("Edward Tolman", "எட்வர்ட் டோல்மன்"), ("B.F. Skinner", "பி.எஃப். ஸ்கின்னர்"), ("E.R. Guthrie", "இ.ஆர். கத்ரி")]),
        ("Unit V", "Unit V: Learning",
         "Who proposed the 'Contiguity Theory of Learning' (One-Trial Learning), stating that a combination of stimuli accompanied by a movement will on its recurrence tend to be followed by that movement?",
         "ஒரே முயற்சியில் தூண்டலும் துலங்கலும் இணைவதால் கற்றல் நிகழும் என்ற 'அண்மைக் கற்றல் கோட்பாட்டை' (Contiguity Theory) முன்வைத்தவர் யார்?",
         "Edwin R. Guthrie", "எட்வின் ஆர். கத்ரி",
         [("E.L. Thorndike", "இ.எல். தார்ண்டைக்"), ("Clark Hull", "கிளார்க் ஹல்"), ("Wolfgang Kohler", "உல்ஃப்கேங் கோலர்")]),
        ("Unit V", "Unit V: Learning",
         "Who developed 'Experiential Learning Theory' featuring the four-stage learning cycle (Concrete Experience, Reflective Observation, Abstract Conceptualization, Active Experimentation)?",
         "அனுபவக் கற்றல் சுழற்சியின் நான்கு நிலைகளைக் கொண்ட 'அனுபவக் கற்றல் கோட்பாட்டை' (Experiential Learning Theory) உருவாக்கியவர் யார்?",
         "David Kolb", "டேவிட் கோல்ப்",
         [("David Ausubel", "டேவிட் ஆசுபெல்"), ("Robert Gagne", "ராபர்ட் காக்னே"), ("Albert Bandura", "ஆல்பர்ட் பண்டுரா")]),
        ("Unit V", "Unit V: Learning",
         "Who proposed 'Self-Efficacy'—a person's belief in their own capability to execute behaviours necessary to achieve specific outcomes?",
         "குறிப்பிட்ட இலக்கை அடையத் தன்னால் முடியும் என்ற நம்பிக்கையான 'தன்-செயல்திறன்' (Self-Efficacy) என்ற கருத்தை முன்வைத்தவர் யார்?",
         "Albert Bandura", "ஆல்பர்ட் பண்டுரா",
         [("Abraham Maslow", "ஆபிரகாம் மாஸ்லோ"), ("Carl Rogers", "கார்ல் ரோஜர்ஸ்"), ("Julian Rotter", "ஜூலியன் ராட்டர்")]),
        ("Unit VI", "Unit VI: Intelligence and Creativity",
         "Who authored 'Frames of Mind' (1983) and proposed the Theory of Multiple Intelligences?",
         "'Frames of Mind' (1983) நூலை எழுதிப் பன்முக நுண்ணறிவுக் கோட்பாட்டை (Multiple Intelligences) முன்வைத்தவர் யார்?",
         "Howard Gardner", "ஹோவர்ட் கார்ட்னர்",
         [("Robert Sternberg", "ராபர்ட் ஸ்டெர்ன்பெர்க்"), ("J.P. Guilford", "ஜே.பி. கில்ஃபோர்ட்"), ("Daniel Goleman", "டேனியல் கோல்மன்")]),
        ("Unit VI", "Unit VI: Intelligence and Creativity",
         "Who coined the term 'Lateral Thinking' to describe solving problems through an indirect, creative approach?",
         "மரபுசாரா, பக்கவாட்டுப் பார்வையில் பிரச்சினைகளுக்குப் புதுமையான தீர்வு காணும் 'பக்கவாட்டுச் சிந்தனை' (Lateral Thinking) என்ற சொல்லை உருவாக்கியவர் யார்?",
         "Edward de Bono", "எட்வர்ட் டி போனோ",
         [("Alex Osborn", "அலெக்ஸ் ஆஸ்போர்ன்"), ("Graham Wallas", "கிரஹாம் வாலஸ்"), ("E. Paul Torrance", "இ. பால் டோரன்ஸ்")]),
        ("Unit VI", "Unit VI: Intelligence and Creativity",
         "Who developed the 'Pass-Along Test' and 'Kohs Block Design Test' (commonly used performance tests of intelligence in India's Bhatia Battery)?",
         "இந்தியாவின் பாட்டியா நுண்ணறிவுச் சோதனைத் தொகுப்பில் இடம்பெறும் 'கோஸ் கட்டை வடிவமைப்புச் சோதனையை' உருவாக்கியவர் யார்?",
         "S.C. Kohs (compiled in India by C.M. Bhatia)", "எஸ்.சி. கோஸ் (இந்தியாவில் சி.எம். பாட்டியாவால் தொகுக்கப்பட்டது)",
         [("Alfred Binet", "ஆல்ஃபிரட் பினே"), ("David Wechsler", "டேவிட் வெக்ஸ்லர்"), ("John Raven", "ஜான் ராவன்")]),
        ("Unit VII", "Unit VII: Motivation and Group Dynamics",
         "Who developed 'Attribution Theory' in education, analyzing how students attribute success or failure to Ability, Effort, Task Difficulty, and Luck?",
         "மாணவர்கள் வெற்றி-தோல்விக்குத் திறமை, முயற்சி, பணி கடினம் மற்றும் அதிர்ஷ்டம் ஆகியவற்றைக் காரணமாகக் கூறுவதை ஆராயும் 'காரணங்கற்பித்தல் கோட்பாட்டை' (Attribution Theory) உருவாக்கியவர் யார்?",
         "Bernard Weiner", "பெர்னார்ட் வீனர்",
         [("David McClelland", "டேவிட் மெக்லீலண்ட்"), ("Abraham Maslow", "ஆபிரகாம் மாஸ்லோ"), ("Victor Vroom", "விக்டர் வ்ரூம்")]),
        ("Unit VII", "Unit VII: Motivation and Group Dynamics",
         "Who proposed 'Self-Determination Theory' highlighting three innate psychological needs: Autonomy, Competence, and Relatedness?",
         "தன்னாட்சி, திறமை மற்றும் உறவுநிலை ஆகிய மூன்று அடிப்படை உளவியல் தேவைகளை வலியுறுத்தும் 'சுய-தீர்மானக் கோட்பாட்டை' முன்வைத்தவர்கள் யார்?",
         "Edward Deci and Richard Ryan", "எட்வர்ட் டெசி மற்றும் ரிச்சர்ட் ரயான்",
         [("Maslow and Rogers", "மாஸ்லோ மற்றும் ரோஜர்ஸ்"), ("McClelland and Atkinson", "மெக்லீலண்ட் மற்றும் அட்கின்சன்"), ("Herzberg and Vroom", "ஹெர்ஸ்பெர்க் மற்றும் வ்ரூம்")]),
        ("Unit VIII", "Unit VIII: Personality and Assessment",
         "Who proposed the 'PEN' biological trait model of personality (Psychoticism, Extraversion, Neuroticism)?",
         "ஆளுமையின் உயிரியல் பண்புக்கூறு மாதிரியான 'PEN' (Psychoticism, Extraversion, Neuroticism) கோட்பாட்டை முன்வைத்தவர் யார்?",
         "Hans Eysenck", "ஹான்ஸ் ஐசன்க்",
         [("Raymond Cattell", "ரேமண்ட் கேட்டல்"), ("Gordon Allport", "கோர்டன் ஆல்போர்ட்"), ("William Sheldon", "வில்லியம் ஷெல்டன்")]),
        ("Unit VIII", "Unit VIII: Personality and Assessment",
         "Who introduced the concept of 'Locus of Control' (Internal vs. External) in personality psychology?",
         "ஆளுமை உளவியலில் 'கட்டுப்பாட்டு மையம்' (Internal vs. External Locus of Control) என்ற கருத்தை அறிமுகப்படுத்தியவர் யார்?",
         "Julian Rotter", "ஜூலியன் ராட்டர்",
         [("Albert Bandura", "ஆல்பர்ட் பண்டுரா"), ("Walter Mischel", "வால்டர் மிஷெல்"), ("Carl Jung", "கார்ல் யுங்")]),
        ("Unit VIII", "Unit VIII: Personality and Assessment",
         "Who published the original 'Taxonomy of Educational Objectives' (Cognitive Domain) in 1956?",
         "1956-இல் 'கல்வி நோக்கங்களின் வகைப்பாட்டியல்' (Taxonomy of Educational Objectives) நூலை வெளியிட்டவர் யார்?",
         "Benjamin S. Bloom", "பெஞ்சமின் எஸ். புளூம்",
         [("Robert Mager", "ராபர்ட் மேகர்"), ("Norman Gronlund", "நார்மன் கிரான்லண்ட்"), ("Ralph Tyler", "ரால்ஃப் டைலர்")]),
        ("Unit IX", "Unit IX: Mental Health and Hygiene",
         "Who developed 'Rational Emotive Behaviour Therapy' (REBT) and the ABC model of emotional disturbance?",
         "'பகுத்தறிவு மனவெழுச்சி நடத்தை சிகிச்சை' (REBT) மற்றும் ABC மாதிரியை உருவாக்கியவர் யார்?",
         "Albert Ellis", "ஆல்பர்ட் எல்லிஸ்",
         [("Aaron Beck", "ஆரோன் பெக்"), ("Carl Rogers", "கார்ல் ரோஜர்ஸ்"), ("Martin Seligman", "மார்ட்டின் செலிக்மேன்")]),
        ("Unit X", "Unit X: Guidance and Counselling",
         "Who developed 'Cognitive Therapy' and the concept of 'Cognitive Triad' in depression?",
         "'அறிவுசார் சிகிச்சை' (Cognitive Therapy) மற்றும் மனச்சோர்வின் அறிவுசார் முக்கோணக் கருத்தை உருவாக்கியவர் யார்?",
         "Aaron T. Beck", "ஆரோன் டி. பெக்",
         [("Albert Ellis", "ஆல்பர்ட் எல்லிஸ்"), ("E.G. Williamson", "இ.ஜி. வில்லியம்சன்"), ("F.C. Thorne", "எஃப்.சி. தார்ன்")]),
    ]
    items = []
    for u, chap, q_en, q_ta, ans_en, ans_ta, dists in entries:
        items.append(_q(
            u, chap, q_en, q_ta, ans_en, ans_ta, dists,
            f"{ans_en} is credited with this foundational contribution in educational and general psychology.",
            f"கல்வி மற்றும் பொது உளவியலில் இந்த முக்கியப் பங்களிப்பை வழங்கியவர் {ans_ta} ஆவார்.",
        ))
    return items


def _gen_reinforcement_scenarios() -> list[dict]:
    """Unit V: 12 Operant Conditioning & Reinforcement Schedule scenario MCQs."""
    u5 = "Unit V"
    c5 = "Unit V: Learning"
    concepts = [
        ("Positive Reinforcement", "நேர்மறை வலுவூட்டல் (Positive Reinforcement)"),
        ("Negative Reinforcement", "எதிர்மறை வலுவூட்டல் (Negative Reinforcement)"),
        ("Positive Punishment", "நேர்மறை தண்டனை (Positive Punishment)"),
        ("Negative Punishment (Response Cost)", "எதிர்மறை தண்டனை (Negative Punishment)"),
        ("Fixed Ratio (FR) Schedule", "நிலையான விகித அட்டவணை (Fixed Ratio)"),
        ("Variable Ratio (VR) Schedule", "மாறும் விகித அட்டவணை (Variable Ratio)"),
        ("Fixed Interval (FI) Schedule", "நிலையான கால இடைவெளி அட்டவணை (Fixed Interval)"),
        ("Variable Interval (VI) Schedule", "மாறும் கால இடைவெளி அட்டவணை (Variable Interval)"),
        ("Shaping (Successive Approximations)", "வடிவமைத்தல் (Shaping)"),
        ("Premack Principle (Grandma's Rule)", "பிரீமாக் விதி (Premack Principle)"),
    ]
    cases = [
        ("A teacher gives a gold star sticker every time a student completes homework neatly, increasing homework completion. This is:", "மாணவர் வீட்டுப்பாடத்தை நேர்த்தியாக முடிக்கும்போதெல்லாம் ஆசிரியர் தங்க நட்சத்திர ஸ்டிக்கர் வழங்கி அந்நடத்தையை அதிகரிப்பது:", 0),
        ("A teacher excuses students from weekend extra homework if they score above 90% on Friday's quiz, strengthening study habits. This is:", "வெள்ளிக்கிழமைத் தேர்வில் 90% மேல் மதிப்பெண் பெற்றால் வார இறுதி வீட்டுப்பாடத்தை ரத்து செய்து படிக்கும் பழக்கத்தை வலுப்படுத்துவது:", 1),
        ("Fastening a car seatbelt turns off the annoying dashboard beeping sound, making the driver always buckle up. This exemplifies:", "கார் இருக்கைப் பட்டையை அணிந்தவுடன் எரிச்சலூட்டும் ஒலி நின்றுவிடுவதால் ஓட்டுநர் எப்போதும் பட்டையை அணிவது:", 1),
        ("A student who talks out of turn is assigned extra written lines to copy, reducing classroom interruptions. This is:", "வகுப்பில் இடையூறு செய்யும் மாணவருக்குக் கூடுதல் எழுத்து வேலை கொடுத்து அந்நடத்தையைக் குறைப்பது:", 2),
        ("A teacher takes away 10 minutes of playground recess because a student broke classroom rules. Removing a pleasant stimulus is:", "வகுப்பு விதியை மீறிய மாணவரின் விளையாட்டு நேரத்தில் 10 நிமிடங்களைக் குறைப்பது (விரும்பத்தக்கதை நீக்குவது):", 3),
        ("A factory worker receives a bonus after assembling every exact batch of 20 toys. This reinforcement schedule is:", "ஒவ்வொரு 20 பொம்மைகளைத் தயாரித்த பிறகும் தொழிலாளிக்கு ஊக்கத்தொகை வழங்கப்படுவது எந்த வலுவூட்டல் அட்டவணை?", 4),
        ("A student earns a library badge after reading every 5 books. This predictable response-count schedule is:", "ஒவ்வொரு 5 புத்தகங்கள் படித்த பிறகும் மாணவர் நூலகப் பதக்கம் பெறுவது:", 4),
        ("Slot machines and fishing reward a person after an unpredictable number of tries, producing the highest resistance to extinction. This is:", "எத்தனை முயற்சிகளுக்குப் பிறகு வெகுமதி கிடைக்கும் எனத் தெரியாததால் மிக உயர்ந்த தொடர் முயற்சியைத் தூண்டும் அட்டவணை:", 5),
        ("Students receive a monthly salary-like stipend or take a scheduled exam every Friday, causing study effort to spike just before the deadline. This is:", "ஒவ்வொரு வெள்ளிக்கிழமையும் தவறாமல் தேர்வு நடத்தப்படுவதால் தேர்வுக்கு முன்பு மட்டும் படிப்பு அதிகரிப்பது எந்த அட்டவணை?", 6),
        ("A teacher conducts surprise pop quizzes at unpredictable times during the semester, keeping students studying steadily. This illustrates:", "ஆசிரியர் எதிர்பாராத நேரங்களில் திடீர்த் தேர்வுகள் (Pop Quizzes) நடத்தி மாணவர்களைத் தொடர்ந்து படிக்க வைப்பது:", 7),
        ("To teach a shy child to speak on stage, the teacher praises him first for standing near the mic, then for saying one word, and finally for delivering a full speech. This is:", "கூச்ச சுபாவமுள்ள குழந்தையை மேடையில் பேச வைக்க ஒவ்வொரு சிறு முன்னேற்றத்திற்கும் பாராட்டு வழங்கிப் படிப்படியாகப் பழக்குவது:", 8),
        ("A parent tells a child, 'You may play video games (high-probability activity) only after finishing your maths homework (low-probability activity).' This applies:", "'கணித வீட்டுப்பாடத்தை முடித்த பிறகே வீடியோ கேம் விளையாடலாம்' எனப் பெற்றோர் கூறுவது எந்த உளவியல் விதி?", 9),
    ]
    items = []
    for idx, (q_en, q_ta, ans_idx) in enumerate(cases):
        corr = concepts[ans_idx]
        others = [concepts[j] for j in range(len(concepts)) if j != ans_idx]
        dists = [others[idx % len(others)], others[(idx + 3) % len(others)], others[(idx + 6) % len(others)]]
        items.append(_q(
            u5, c5, q_en, q_ta, corr[0], corr[1], dists,
            f"This classroom/real-world example illustrates '{corr[0]}' in Skinnerian Operant Conditioning.",
            f"இந்த எடுத்துக்காட்டு செயல்படு ஆக்கநிலையிறுத்தத்தில் உள்ள '{corr[1]}' என்ற கருத்தை விளக்குகிறது.",
        ))
    return items


def _gen_blooms_taxonomy() -> list[dict]:
    """Unit VIII: 12 Revised Bloom's Taxonomy Cognitive Level MCQs."""
    u8 = "Unit VIII"
    c8 = "Unit VIII: Personality and Assessment"
    levels = [
        ("Remembering", "நினைவுகூர்தல் (Remembering)"),
        ("Understanding", "புரிந்துகொள்ளுதல் (Understanding)"),
        ("Applying", "பயன்படுத்துதல் (Applying)"),
        ("Analyzing", "பகுப்பாய்வு செய்தல் (Analyzing)"),
        ("Evaluating", "மதிப்பிடுதல் (Evaluating)"),
        ("Creating", "உருவாக்குதல் (Creating)"),
    ]
    cases = [
        ("A teacher asks students to 'list the names of the eight planets in the solar system'. Which Revised Bloom's level is targeted?", "சூரியக் குடும்பத்தின் எட்டுக் கோள்களின் பெயர்களைப் 'பட்டியலிடுமாறு' ஆசிரியர் கேட்பது புளூம் வகைப்பாட்டின் எந்த நிலை?", 0),
        ("Asking learners to 'define Newton's First Law of Motion verbatim' assesses which cognitive level?", "நியூட்டனின் முதல் இயக்க விதியை 'வரையறுக்கச்' சொல்வது எந்த அறிவுசார் நிலையை அளவிடுகிறது?", 0),
        ("A teacher asks students to 'explain the water cycle in their own words and summarize the chapter'. This targets:", "நீர்ச்சுழற்சியைத் 'தங்கள் சொந்த நடையில் விளக்கவும் சுருக்கமாக எழுதவும்' கேட்பது எந்த நிலை?", 1),
        ("Asking students to 'classify given substances into acids, bases, and salts with examples' assesses:", "கொடுக்கப்பட்ட பொருட்களை அமிலம், காரம், உப்பு என 'வகைப்படுத்தச்' சொல்வது எந்த நிலை?", 1),
        ("Students are asked to 'solve a new word problem on Simple Interest using the formula SI = PNR/100'. This demonstrates:", "SI = PNR/100 சூத்திரத்தைப் பயன்படுத்தி புதிய கணக்கைத் 'தீர்க்குமாறு' கேட்பது எந்த நிலை?", 2),
        ("A science teacher asks learners to 'demonstrate osmosis using a potato osmoscope in the laboratory'. This falls under:", "உருளைக்கிழங்கைக் கொண்டு சவ்வூடுபரவலை ஆய்வகத்தில் 'செய்து காட்டுமாறு' கேட்பது எந்த நிலை?", 2),
        ("Asking students to 'compare and contrast plant cells and animal cells and identify structural causes of differences' tests:", "தாவர மற்றும் விலங்கு செல்களை 'ஒப்பிட்டு வேறுபடுத்தி' அவற்றின் கட்டமைப்புக் காரணங்களை ஆராயச் சொல்வது:", 3),
        ("A history teacher asks learners to 'break down the economic, political, and social causes of the 1857 Revolt'. This targets:", "1857 புரட்சியின் பொருளாதார, அரசியல் மற்றும் சமூகக் காரணங்களைப் 'பகுத்து ஆராயச்' சொல்வது:", 3),
        ("Students are asked to 'critically judge whether nuclear energy is a sustainable choice for India and justify their stance with evidence'. This targets:", "இந்தியாவிற்கு அணுமின்சக்தி உகந்ததா எனச் சான்றுகளுடன் 'விமர்சனப் பூர்வமாகத் தீர்ப்பளித்து நியாயப்படுத்தச்' சொல்வது:", 4),
        ("Asking learners to 'appraise two competing research methods and defend which one is more valid' assesses:", "இரு ஆய்வு முறைகளை 'மதிப்பிட்டு எது ஏற்புடையது என வாதாடச்' சொல்வது எந்த நிலை?", 4),
        ("A teacher asks students to 'design an original eco-friendly rainwater harvesting model for their school campus'. This targets:", "பள்ளி வளாகத்திற்கெனப் புதிய மழைநீர் சேகரிப்பு மாதிரியை 'வடிவமைக்குமாறு' கேட்பது புளூம் வகைப்பாட்டின் எந்த நிலை?", 5),
        ("Asking learners to 'compose an original poem or construct a new hypothesis to test in an experiment' assesses:", "புதிய கவிதை 'இயற்றவும்' அல்லது பரிசோதனைக்கான புதிய கருதுகோளை 'உருவாக்கவும்' கேட்பது:", 5),
    ]
    items = []
    for idx, (q_en, q_ta, ans_idx) in enumerate(cases):
        corr = levels[ans_idx]
        others = [levels[j] for j in range(len(levels)) if j != ans_idx]
        dists = [others[idx % len(others)], others[(idx + 2) % len(others)], others[(idx + 4) % len(others)]]
        items.append(_q(
            u8, c8, q_en, q_ta, corr[0], corr[1], dists,
            f"This instructional objective aligns with the '{corr[0]}' level of Anderson & Krathwohl's Revised Bloom's Taxonomy.",
            f"இந்தக் கற்றல் நோக்கம் திருத்தப்பட்ட புளூம் வகைப்பாட்டியலின் '{corr[1]}' நிலைக்குப் பொருந்தும்.",
        ))
    return items


def _gen_educational_statistics() -> list[dict]:
    """Unit VIII: 16 Educational Statistics & Assessment calculation MCQs."""
    u8 = "Unit VIII"
    c8 = "Unit VIII: Personality and Assessment"
    items = []

    # 5 Mean questions
    mean_cases = [
        ([10, 20, 30, 40, 50], 30),
        ([12, 18, 24, 30, 36], 24),
        ([15, 25, 35, 45], 30),
        ([8, 12, 16, 20, 24], 16),
        ([60, 70, 80, 90, 100], 80),
    ]
    for scores, ans in mean_cases:
        s_str = ", ".join(map(str, scores))
        dists = [(str(ans - 2), str(ans - 2)), (str(ans + 2), str(ans + 2)), (str(ans + 5), str(ans + 5))]
        items.append(_q(
            u8, c8,
            f"Find the Arithmetic Mean of the following student test scores: {s_str}.",
            f"பின்வரும் மாணவர் தேர்வு மதிப்பெண்களின் கூட்டுச் சராசரியைக் (Mean) காண்க: {s_str}.",
            str(ans), str(ans), dists,
            f"Mean = Sum / Count = {sum(scores)} / {len(scores)} = {ans}.",
            f"சராசரி = கூடுதல் / எண்ணிக்கை = {sum(scores)} / {len(scores)} = {ans}.",
        ))

    # 4 Median questions
    median_cases = [
        ([14, 22, 18, 30, 26], 22),
        ([55, 40, 75, 60, 50], 55),
        ([10, 20, 30, 40], 25),
        ([12, 16, 20, 24, 28, 32], 22),
    ]
    for scores, ans in median_cases:
        s_str = ", ".join(map(str, scores))
        dists = [(str(ans - 4), str(ans - 4)), (str(ans + 4), str(ans + 4)), (str(ans + 2), str(ans + 2))]
        items.append(_q(
            u8, c8,
            f"What is the Median of the following classroom scores: {s_str}?",
            f"பின்வரும் வகுப்பறை மதிப்பெண்களின் இடைநிலை அளவு (Median) என்ன: {s_str}?",
            str(ans), str(ans), dists,
            f"Arranging in ascending order ({', '.join(map(str, sorted(scores)))}), the middle value is {ans}.",
            f"ஏறுவரிசையில் ({', '.join(map(str, sorted(scores)))}) அடுக்கும்போது நடுமதிப்பு {ans} ஆகும்.",
        ))

    # 3 Mode / Range questions
    items.append(_q(
        u8, c8,
        "Find the Mode of the following test scores: 12, 15, 18, 15, 20, 15, 22.",
        "பின்வரும் தேர்வு மதிப்பெண்களின் முகடு (Mode) காண்க: 12, 15, 18, 15, 20, 15, 22.",
        "15", "15", [("18", "18"), ("20", "20"), ("12", "12")],
        "Mode is the most frequently occurring score; 15 appears three times.",
        "மிக அதிக முறை இடம்பெறும் மதிப்பெண் முகடு எனப்படும்; இங்கு 15 மூன்று முறை வந்துள்ளது.",
    ))
    items.append(_q(
        u8, c8,
        "If the highest score in an achievement test is 94 and the lowest score is 38, what is the Range?",
        "ஒரு அடைவுத் தேர்வில் அதிகபட்ச மதிப்பெண் 94 மற்றும் குறைந்தபட்ச மதிப்பெண் 38 எனில், அதன் வீச்சு (Range) என்ன?",
        "56", "56", [("52", "52"), ("66", "66"), ("46", "46")],
        "Range = Highest Score − Lowest Score = 94 − 38 = 56.",
        "வீச்சு = அதிகபட்ச மதிப்பெண் − குறைந்தபட்ச மதிப்பெண் = 94 − 38 = 56.",
    ))
    items.append(_q(
        u8, c8,
        "In a test where Mean = 50 and Standard Deviation (SD) = 10, what is the Z-score of a student who scored 70?",
        "சராசரி (Mean) = 50 மற்றும் திட்ட விலக்கம் (SD) = 10 கொண்ட தேர்வில் 70 மதிப்பெண் பெற்ற மாணவரின் Z-மதிப்பெண் என்ன?",
        "+2.0", "+2.0", [("+1.0", "+1.0"), ("-2.0", "-2.0"), ("+1.5", "+1.5")],
        "Z = (X − Mean) / SD = (70 − 50) / 10 = +2.0.",
        "Z = (X − சராசரி) / SD = (70 − 50) / 10 = +2.0.",
    ))

    # 4 Z-score & T-score questions
    zt_cases = [
        (60, 10, 45, "-1.5", "Z = (45 − 60) / 10 = -1.5.", "Z-மதிப்பெண் = (45 − 60) / 10 = -1.5 ஆகும்."),
        (75, 5, 85, "+2.0", "Z = (85 − 75) / 5 = +2.0.", "Z-மதிப்பெண் = (85 − 75) / 5 = +2.0 ஆகும்."),
    ]
    for mean, sd, x, ans, exp_en, exp_ta in zt_cases:
        dists = [("+1.0", "+1.0"), ("-1.0", "-1.0"), ("+0.5", "+0.5")]
        items.append(_q(
            u8, c8,
            f"In a standardized test with Mean = {mean} and SD = {sd}, compute the Z-score for a raw score of {x}.",
            f"சராசரி = {mean} மற்றும் திட்ட விலக்கம் = {sd} கொண்ட தரப்படுத்தப்பட்ட தேர்வில் {x} மதிப்பெண்ணுக்கான Z-மதிப்பெண் என்ன?",
            ans, ans, dists, exp_en, exp_ta,
        ))

    for z_val, t_val, d_vals in [(1, 60, [70, 50, 40]), (-1, 40, [60, 50, 30])]:
        dists = [(str(v), str(v)) for v in d_vals]
        items.append(_q(
            u8, c8,
            f"Using the standard formula T = 50 + 10Z, what is the T-score corresponding to a Z-score of {z_val:+d}?",
            f"T = 50 + 10Z என்ற சூத்திரத்தைப் பயன்படுத்தி, Z = {z_val:+d} என்பதற்கான T-மதிப்பெண்ணைக் காண்க.",
            str(t_val), str(t_val), dists,
            f"T = 50 + 10({z_val:+d}) = {t_val}.",
            f"சூத்திரத்தின்படி T-மதிப்பெண் = 50 + 10({z_val:+d}) = {t_val} ஆகும்.",
        ))

    return items


def _gen_lewin_conflicts() -> list[dict]:
    """Unit IX: 8 Kurt Lewin Conflict Type scenario MCQs."""
    u9 = "Unit IX"
    c9 = "Unit IX: Mental Health and Hygiene"
    ctypes = [
        ("Approach–Approach Conflict", "அணுகல்–அணுகல் மனப்போராட்டம் (Approach–Approach)"),
        ("Avoidance–Avoidance Conflict", "விலகல்–விலகல் மனப்போராட்டம் (Avoidance–Avoidance)"),
        ("Approach–Avoidance Conflict", "அணுகல்–விலகல் மனப்போராட்டம் (Approach–Avoidance)"),
        ("Double Approach–Avoidance Conflict", "இரட்டை அணுகல்–விலகல் மனப்போராட்டம் (Double Approach–Avoidance)"),
    ]
    cases = [
        ("A top student receives full scholarships to two equally prestigious universities at the same time and must choose one. This is:", "சிறந்த மாணவருக்கு இரண்டு சமமான புகழ்பெற்ற பல்கலைக்கழகங்களிலும் முழு உதவித்தொகை கிடைத்து ஒன்றைத் தேர்வு செய்ய வேண்டிய நிலை:", 0),
        ("A child wants to eat both a favourite chocolate cake and a favourite ice cream, but is allowed only one. This exemplifies:", "ஒரு குழந்தை தனக்கு மிகவும் பிடித்த சாக்லேட் கேக் மற்றும் ஐஸ்கிரீம் ஆகிய இரண்டில் ஒன்றை மட்டுமே தேர்ந்தெடுக்க வேண்டிய நிலை:", 0),
        ("A student must choose between studying a subject he strongly dislikes or failing the examination ('caught between the devil and the deep blue sea'). This is:", "பிடிக்காத பாடத்தைப் படிப்பதா அல்லது தேர்வில் தோல்வியடைவதா என்ற இரு விரும்பத்தகாத நிலைகளுக்கு இடையிலான போராட்டம்:", 1),
        ("An employee must either stay in an abusive job he hates or resign and face severe unemployment. This illustrates:", "பிடிக்காத வேலையில் தொடர்வதா அல்லது வேலையை விட்டுவிட்டு வேலையின்மையைச் சந்திப்பதா என்ற மனப்போராட்டம்:", 1),
        ("A student wants to join a prestigious medical college (attractive) but dreads the 5 years of intense hard work and high fees (unattractive). This is:", "புகழ்பெற்ற மருத்துவக் கல்லூரியில் சேர ஆசைப்படும் மாணவர் அதன் கடுமையான படிப்பு மற்றும் அதிகக் கட்டணத்தை நினைத்துத் தயங்குவது:", 2),
        ("A diabetic person craves a delicious sweet dessert (positive) but fears a dangerous blood-sugar spike (negative). This single-goal conflict is:", "சர்க்கரை நோயாளி இனிப்பு உண்ண ஆசைப்பட்டாலும் சர்க்கரை அளவு உயரும் எனப் பயப்படுவது ஒரே இலக்கில் ஏற்படும்:", 2),
        ("A graduate must choose between Job A (high salary, far from family) and Job B (near family, low salary). Each option has both pros and cons. This is:", "அதிக சம்பளம் ஆனால் குடும்பத்தை விட்டுத் தூரமான வேலை A மற்றும் குடும்பத்திற்கு அருகில் ஆனால் குறைந்த சம்பளமான வேலை B ஆகியவற்றுள் தேர்வு செய்வது:", 3),
        ("A student deciding between College X (great faculty, high fees) and College Y (low fees, poor hostel facilities) faces:", "சிறந்த பேராசிரியர்கள்-அதிக கட்டணம் கொண்ட கல்லூரி X மற்றும் குறைந்த கட்டணம்-மோசமான விடுதி கொண்ட கல்லூரி Y இடையே முடிவெடுப்பது:", 3),
    ]
    items = []
    for q_en, q_ta, ans_idx in cases:
        corr = ctypes[ans_idx]
        dists = [ctypes[j] for j in range(4) if j != ans_idx]
        items.append(_q(
            u9, c9, q_en, q_ta, corr[0], corr[1], dists,
            f"In Kurt Lewin's classification of psychological conflicts, this scenario represents {corr[0]}.",
            f"கர்ட் லெவினின் மனப்போராட்ட வகைப்பாட்டின்படி இந்தச் சூழல் '{corr[1]}' ஆகும்.",
        ))
    return items


def _gen_gardner_intelligences() -> list[dict]:
    """Unit VI: 8 Howard Gardner Multiple Intelligences profile MCQs."""
    u6 = "Unit VI"
    c6 = "Unit VI: Intelligence and Creativity"
    m_types = [
        ("Linguistic Intelligence", "மொழி நுண்ணறிவு (Linguistic)"),
        ("Logical-Mathematical Intelligence", "தர்க்க-கணித நுண்ணறிவு (Logical-Mathematical)"),
        ("Spatial Intelligence", "இடவெளி நுண்ணறிவு (Spatial)"),
        ("Bodily-Kinesthetic Intelligence", "உடல்-இயக்க நுண்ணறிவு (Bodily-Kinesthetic)"),
        ("Musical Intelligence", "இசை நுண்ணறிவு (Musical)"),
        ("Interpersonal Intelligence", "பிறரிடை நுண்ணறிவு (Interpersonal)"),
        ("Intrapersonal Intelligence", "தன்னக நுண்ணறிவு (Intrapersonal)"),
        ("Naturalistic Intelligence", "இயற்கை நுண்ணறிவு (Naturalistic)"),
    ]
    profiles = [
        ("Poets, journalists, lawyers, and persuasive public speakers predominantly display high:", "கவிஞர்கள், பத்திரிகையாளர்கள், வழக்கறிஞர்கள் மற்றும் சிறந்த பேச்சாளர்களிடம் மேலோங்கிக் காணப்படும் நுண்ணறிவு:", 0),
        ("Scientists, mathematicians, and computer programmers who excel at pattern detection and deductive logic display high:", "விஞ்ஞானிகள், கணிதவியலாளர்கள் மற்றும் கணினி நிரலாளர்களிடம் மேலோங்கிக் காணப்படும் நுண்ணறிவு:", 1),
        ("Architects, pilots, sculptors, and chess masters who accurately visualize 3D shapes and maps possess high:", "கட்டடக் கலைஞர்கள், விமானிகள், சிற்பிகள் மற்றும் சதுரங்க வீரர்களிடம் மேலோங்கிக் காணப்படும் நுண்ணறிவு:", 2),
        ("Classical dancers, surgeons, gymnasts, and athletes with superb physical coordination exhibit high:", "நடனக் கலைஞர்கள், அறுவை சிகிச்சை மருத்துவர்கள் மற்றும் விளையாட்டு வீரர்களிடம் மேலோங்கிக் காணப்படும் நுண்ணறிவு:", 3),
        ("Composers, singers, and conductors sensitive to rhythm, pitch, melody, and timbre demonstrate high:", "இசையமைப்பாளர்கள், பாடகர்கள் மற்றும் தாளம்-சுருதி உணர்வு கொண்டவர்களிடம் காணப்படும் நுண்ணறிவு:", 4),
        ("Counsellors, teachers, social workers, and leaders skilled at reading others' moods and motivations possess high:", "அறிவுரையாளர்கள், ஆசிரியர்கள் மற்றும் பிறரின் உணர்வுகளை எளிதில் புரிந்துகொள்ளும் தலைவர்களிடம் காணப்படும் நுண்ணறிவு:", 5),
        ("Philosophers, spiritual thinkers, and reflective individuals with deep awareness of their own emotions and values show high:", "தத்துவஞானிகள் மற்றும் தன் சொந்த உணர்வுகள், பலம், பலவீனங்களை ஆழமாக அறிந்தவர்களிடம் காணப்படும் நுண்ணறிவு:", 6),
        ("Botanists, wildlife conservationists, and farmers skilled at recognizing and classifying flora and fauna display high:", "தாவரவியலாளர்கள், வனவிலங்கு ஆய்வாளர்கள் மற்றும் இயற்கையை நுட்பமாக வகைப்படுத்தும் விவசாயிகளிடம் காணப்படும் நுண்ணறிவு:", 7),
    ]
    items = []
    for idx, (q_en, q_ta, ans_idx) in enumerate(profiles):
        corr = m_types[ans_idx]
        others = [m_types[j] for j in range(len(m_types)) if j != ans_idx]
        dists = [others[idx % len(others)], others[(idx + 2) % len(others)], others[(idx + 4) % len(others)]]
        items.append(_q(
            u6, c6, q_en, q_ta, corr[0], corr[1], dists,
            f"According to Howard Gardner's Multiple Intelligences Theory, these professionals exemplify {corr[0]}.",
            f"ஹோவர்ட் கார்ட்னரின் பன்முக நுண்ணறிவுக் கோட்பாட்டின்படி இவர்களிடம் '{corr[1]}' மேலோங்கி இருக்கும்.",
        ))
    return items


def _gen_bronfenbrenner_systems() -> list[dict]:
    """Unit IV: 5 Bronfenbrenner Ecological Systems scenario MCQs."""
    u4 = "Unit IV"
    c4 = "Unit IV: Social, Emotional and Moral Development"
    systems = [
        ("Microsystem", "நுண்மண்டலம் (Microsystem)"),
        ("Mesosystem", "இடைமண்டலம் (Mesosystem)"),
        ("Exosystem", "புறமண்டலம் (Exosystem)"),
        ("Macrosystem", "பெருமண்டலம் (Macrosystem)"),
        ("Chronosystem", "காலமண்டலம் (Chronosystem)"),
    ]
    cases = [
        ("In Bronfenbrenner's Ecological Theory, the immediate environments with which a child directly interacts daily (family, school, peers) constitute the:", "பிரான்ஃபென்பிரென்னரின் சூழலியல் கோட்பாட்டில் குழந்தை தினமும் நேரடியாகத் தொடர்பு கொள்ளும் குடும்பம், பள்ளி, நண்பர்கள் ஆகியவை எந்த மண்டலம்?", 0),
        ("The interaction and communication between a child's parents and school teachers (e.g., Parent-Teacher Meeting) belongs to Bronfenbrenner's:", "குழந்தையின் பெற்றோருக்கும் பள்ளி ஆசிரியருக்கும் இடையிலான தொடர்பு (பெற்றோர்-ஆசிரியர் சந்திப்பு) எந்த மண்டலத்தைச் சேர்ந்தது?", 1),
        ("A parent's stressful workplace schedule indirectly affects a child's home routine even though the child never visits the office. This is part of the:", "குழந்தை நேரடியாகச் செல்லாத பெற்றோரின் பணியிடச் சூழல் மறைமுகமாகக் குழந்தையைப் பாதிப்பது எந்த மண்டலம்?", 2),
        ("Broad cultural values, national education laws, customs, and socioeconomic ideologies influencing a child belong to the:", "குழந்தையின் வளர்ச்சியில் தாக்கம் செலுத்தும் பரந்த பண்பாட்டு விழுமியங்கள், தேசியச் சட்டங்கள் மற்றும் சமூக நம்பிக்கைகள் எந்த மண்டலம்?", 3),
        ("Major life transitions and socio-historical changes over time (such as the COVID-19 pandemic or parental divorce) are represented by the:", "காலப்போக்கில் ஏற்படும் முக்கிய வாழ்க்கை மாற்றங்கள் மற்றும் வரலாற்று நிகழ்வுகள் (எ.கா. பெருந்தொற்றுக் காலம்) எந்த மண்டலத்தில் அடங்கும்?", 4),
    ]
    items = []
    for idx, (q_en, q_ta, ans_idx) in enumerate(cases):
        corr = systems[ans_idx]
        others = [systems[j] for j in range(len(systems)) if j != ans_idx]
        dists = others[:3]
        items.append(_q(
            u4, c4, q_en, q_ta, corr[0], corr[1], dists,
            f"In Urie Bronfenbrenner's Ecological Systems Theory, this corresponds directly to the {corr[0]}.",
            f"யூரி பிரான்ஃபென்பிரென்னரின் சூழலியல் அமைப்புக் கோட்பாட்டில் இது '{corr[1]}' எனப்படும்.",
        ))
    return items


def _gen_gagne_hierarchy() -> list[dict]:
    """Unit V: 8 Robert Gagne's 8 Types of Learning Hierarchy MCQs."""
    u5 = "Unit V"
    c5 = "Unit V: Learning"
    types = [
        ("Signal Learning (Level 1)", "சமிக்ஞைக் கற்றல் (நிலை 1)"),
        ("Stimulus-Response Learning (Level 2)", "தூண்டல்-துலங்கல் கற்றல் (நிலை 2)"),
        ("Chaining (Level 3)", "சங்கிலித் தொடர் கற்றல் (நிலை 3)"),
        ("Verbal Association (Level 4)", "சொல் இணைப்புக் கற்றல் (நிலை 4)"),
        ("Discrimination Learning (Level 5)", "வேறுபடுத்திக் கற்றல் (நிலை 5)"),
        ("Concept Learning (Level 6)", "கருத்துக் கற்றல் (நிலை 6)"),
        ("Rule Learning (Level 7)", "விதிக் கற்றல் (நிலை 7)"),
        ("Problem Solving (Level 8)", "பிரச்சினை தீர்த்தல் கற்றல் (நிலை 8)"),
    ]
    cases = [
        ("In Robert Gagne's 8-level Hierarchy of Learning, the lowest level—equivalent to Pavlov's Classical Conditioning—is:", "ராபர்ட் காக்னேயின் 8-நிலை கற்றல் படிநிலையில் பாவ்லோவின் தொன்மை ஆக்கநிலையிறுத்தத்திற்கு இணையான மிகக் கீழ்நிலை எது?", 0),
        ("Learning a voluntary motor connection between a specific stimulus and a rewarded response (similar to Skinner's Operant Conditioning) is Gagne's:", "குறிப்பிட்ட தூண்டலுக்கும் வலுவூட்டப்பட்ட துலங்கலுக்கும் இடையே தொடர்பு ஏற்படுவது (ஸ்கின்னரின் முறை போன்றது) காக்னேயின் எந்த நிலை?", 1),
        ("Linking two or more previously learned motor S-R steps in sequence—such as unlocking a door or tying shoelaces—is Gagne's:", "கதவைத் திறத்தல் அல்லது காலணி நாடா கட்டுதல் போலப் பல இயக்கப் படிகளை வரிசையாக இணைப்பது காக்னேயின் எந்த நிலை?", 2),
        ("Connecting verbal chains such as learning foreign-language vocabulary translations or memorizing a poem represents Gagne's:", "பிறமொழிச் சொற்களுக்குப் பொருள் அறிதல் அல்லது பாடல் வரிகளைத் தொடராகக் கற்பது காக்னேயின் எந்த நிலை?", 3),
        ("Learning to make different appropriate responses to similar-looking stimuli (e.g., distinguishing confusingly similar letters or bird species) is Gagne's:", "ஒத்த தோற்றமுடைய தூண்டல்களிடையே நுட்பமான வேறுபாட்டை அறிந்து துலங்குவது காக்னேயின் எந்த நிலை?", 4),
        ("Responding to a whole class of objects based on shared abstract properties (e.g., identifying any three-sided closed figure as a 'triangle') is Gagne's:", "பொதுவான பண்புகளின் அடிப்படையில் ஒரு தொகுதியை இனங்காணுதல் (எ.கா. முக்கோணம் என்ற கருத்து) காக்னேயின் எந்த நிலை?", 5),
        ("Chaining two or more concepts together to understand a scientific law or mathematical principle (e.g., 'Metals expand on heating') is Gagne's:", "இரண்டு அல்லது அதற்கு மேற்பட்ட கருத்துகளை இணைத்து 'உலோகங்கள் வெப்பத்தால் விரிவடையும்' போன்ற விதியைக் கற்பது:", 6),
        ("Which is the HIGHEST level in Gagne's Hierarchy of Learning, where learners combine previously learned rules to invent solutions to novel situations?", "காக்னேயின் கற்றல் படிநிலையில் முன்னர் கற்ற விதிகளை இணைத்துப் புதிய சூழலுக்குத் தீர்வு காணும் மிக உயர்ந்த நிலை எது?", 7),
    ]
    items = []
    for idx, (q_en, q_ta, ans_idx) in enumerate(cases):
        corr = types[ans_idx]
        others = [types[j] for j in range(len(types)) if j != ans_idx]
        dists = [others[idx % len(others)], others[(idx + 2) % len(others)], others[(idx + 4) % len(others)]]
        items.append(_q(
            u5, c5, q_en, q_ta, corr[0], corr[1], dists,
            f"In Gagne's Conditions of Learning (1965), this defines {corr[0]}.",
            f"காக்னேயின் கற்றல் படிநிலையில் (1965) இது '{corr[1]}' என வரையறுக்கப்படுகிறது.",
        ))
    return items


def _gen_guidance_scenarios() -> list[dict]:
    """Unit X: 8 Guidance & Counselling practical classroom scenarios."""
    u10 = "Unit X"
    c10 = "Unit X: Guidance and Counselling"
    cases = [
        (
            "A Class 12 student is confused about whether to pursue Engineering, Medicine, or Pure Sciences as a career. Which type of guidance is MOST directly needed?",
            "12-ஆம் வகுப்பு மாணவர் பொறியியல், மருத்துவம் அல்லது அடிப்படை அறிவியல் ஆகியவற்றுள் எந்தத் தொழிலைத் தேர்ந்தெடுப்பது எனக் குழம்புகிறார். இவருக்கு மிகத் தேவையான வழிகாட்டல் எது?",
            "Vocational Guidance", "தொழில் வழிகாட்டல் (Vocational Guidance)",
            [("Health Guidance", "உடல்நல வழிகாட்டல்"), ("Moral Guidance", "ஒழுக்க வழிகாட்டல்"), ("Recreational Guidance", "பொழுதுபோக்கு வழிகாட்டல்")],
        ),
        (
            "A student experiencing severe exam anxiety and low self-esteem after a family bereavement requires which type of guidance?",
            "குடும்ப இழப்பிற்குப் பிறகு கடும் தேர்வுப் பயமும் தாழ்வு மனப்பான்மையும் கொண்ட மாணவருக்குத் தேவைப்படும் வழிகாட்டல் எது?",
            "Personal-Emotional Guidance", "தனிநபர் மனவெழுச்சி வழிகாட்டல் (Personal Guidance)",
            [("Vocational Guidance", "தொழில் வழிகாட்டல்"), ("Placement Service", "பணி அமர்த்தல் சேவை"), ("Occupational Information Service", "தொழில் தகவல் சேவை")],
        ),
        (
            "A counsellor listens patiently without interrupting, reflects the student's feelings empathetically, and lets the student choose their own plan of action. This approach is:",
            "அறிவுரையாளர் குறுக்கிடாமல் பொறுமையாகக் கேட்டு, மாணவரின் உணர்வுகளைப் புரிந்துகொண்டு, மாணவரே தன் தீர்வைத் தேர்ந்தெடுக்க உதவுவது:",
            "Non-Directive (Client-Centered) Counselling", "நெறிப்படுத்தா (அறிவுரை நாடுநர் மைய) அறிவுரை பகர்தல்",
            [("Directive Counselling", "நெறிப்படுத்தும் அறிவுரை பகர்தல்"), ("Authoritarian Counselling", "அதிகாரத்துவ அறிவுரை பகர்தல்"), ("Punitive Counselling", "தண்டனை அறிவுரை பகர்தல்")],
        ),
        (
            "During a counselling session with a very young child who lacks self-insight, the counsellor administers tests, diagnoses the cause, and clearly advises a concrete study schedule. This is:",
            "சுயபுரிதல் குறைந்த சிறு மாணவருக்குச் சோதனைகள் நடத்தி, காரணத்தைக் கண்டறிந்து, தெளிவான படிப்பு அட்டவணையை அறிவுரையாளரே பரிந்துரைப்பது:",
            "Directive Counselling", "நெறிப்படுத்தும் அறிவுரை பகர்தல் (Directive Counselling)",
            [("Non-Directive Counselling", "நெறிப்படுத்தா அறிவுரை பகர்தல்"), ("Play Therapy", "விளையாட்டுச் சிகிச்சை"), ("Group Brainstorming", "குழு மூளைச்சலவை")],
        ),
        (
            "A school counsellor starts a session with warm non-directive listening to build trust, and later shifts to directive career-aptitude testing and advice. This flexible style is:",
            "தொடக்கத்தில் நம்பிக்கை வளர்க்க நெறிப்படுத்தா முறையிலும் பின்னர் தேவைக்கேற்ப நெறிப்படுத்தும் சோதனை மற்றும் ஆலோசனையிலும் செயல்படுவது:",
            "Eclectic Counselling", "கலப்பு அறிவுரை பகர்தல் (Eclectic Counselling)",
            [("Strictly Directive Counselling", "கண்டிப்பான நெறிப்படுத்தும் முறை"), ("Strictly Non-Directive Counselling", "கண்டிப்பான நெறிப்படுத்தா முறை"), ("Psychoanalytic Free Association", "உளப்பகுப்பாய்வு சுதந்திர இணைப்பு")],
        ),
        (
            "Which guidance service helps newly admitted Class 6 students familiarize themselves with school rules, library, laboratories, and teachers?",
            "புதிதாக 6-ஆம் வகுப்பில் சேர்ந்த மாணவர்கள் பள்ளி விதிகள், நூலகம், ஆய்வகங்கள் மற்றும் ஆசிரியர்களை அறிந்துகொள்ள உதவும் வழிகாட்டல் சேவை எது?",
            "Orientation Service", "அறிமுகச் சேவை (Orientation Service)",
            [("Follow-up Service", "பின்தொடர்தல் சேவை"), ("Placement Service", "பணி அமர்த்தல் சேவை"), ("Remedial Clinical Service", "மருத்துவத் தீர்வு சேவை")],
        ),
        (
            "Which standardized test battery is specifically designed to measure multiple specific aptitudes such as Verbal Reasoning, Numerical Ability, and Mechanical Reasoning for career guidance?",
            "தொழில் வழிகாட்டலுக்காகச் சொல் பகுத்தறிவு, எண் திறன், இயந்திரப் பகுத்தறிவு போன்ற பல நாட்டங்களை அளவிட வடிவமைக்கப்பட்ட தரப்படுத்தப்பட்ட சோதனை எது?",
            "DAT (Differential Aptitude Test)", "DAT (வேறுபட்ட நாட்டச் சோதனை)",
            [("Rorschach Inkblot Test", "ரோர்ஷாக் மைத்தடச் சோதனை"), ("Anecdotal Record", "நிகழ்வுப் பதிவேடு"), ("Sociogram", "சமூக வரைபடம்")],
        ),
        (
            "What is the most important ethical obligation of a school counsellor regarding sensitive personal information shared by a student?",
            "மாணவர் பகிர்ந்துகொள்ளும் தனிப்பட்ட ரகசியத் தகவல்கள் குறித்துப் பள்ளி அறிவுரையாளரின் மிக முக்கிய நெறிமுறைக் கடமை என்ன?",
            "Maintaining strict Confidentiality (except when there is imminent danger of harm)", "கடுமையான ரகசியக்காப்பைப் பேணுதல் (உயிருக்கு ஆபத்து உள்ள சூழலைத் தவிர)",
            [("Sharing the details openly in the staff room for discussion", "ஆசிரியர் அறையில் அனைவரிடமும் வெளிப்படையாகப் பகிர்தல்"), ("Posting the student's problems on the school notice board", "மாணவரின் பிரச்சினையைப் பள்ளி அறிவிப்புப் பலகையில் ஒட்டுதல்"), ("Discussing the student's case with classmates", "மாணவரின் பிரச்சினையைச் சக மாணவர்களிடம் விவாதித்தல்")],
        ),
    ]
    items = []
    for q_en, q_ta, corr_en, corr_ta, dists in cases:
        items.append(_q(
            u10, c10, q_en, q_ta, corr_en, corr_ta, dists,
            f"In school guidance and counselling practice, this situation clearly calls for '{corr_en}'.",
            f"பள்ளி வழிகாட்டல் மற்றும் அறிவுரை பகர்தல் நடைமுறையில் இச்சூழலுக்கு '{corr_ta}' மிகப் பொருத்தமானதாகும்.",
        ))
    return items


def generate_questions() -> list[dict]:
    """Generate 340+ unique, schema-compliant bilingual TNTET Paper 2 Psychology MCQs."""
    questions: list[dict] = []
    questions.extend(_handcrafted_units_1_to_5())
    questions.extend(_handcrafted_units_6_to_10())
    questions.extend(_gen_iq_calculations())
    questions.extend(_gen_iq_classification())
    questions.extend(_gen_erikson_stages())
    questions.extend(_gen_piaget_scenarios())
    questions.extend(_gen_kohlberg_stages())
    questions.extend(_gen_defense_mechanisms())
    questions.extend(_gen_learning_disabilities())
    questions.extend(_gen_psychologists_and_theories())
    questions.extend(_gen_reinforcement_scenarios())
    questions.extend(_gen_blooms_taxonomy())
    questions.extend(_gen_educational_statistics())
    questions.extend(_gen_lewin_conflicts())
    questions.extend(_gen_gardner_intelligences())
    questions.extend(_gen_bronfenbrenner_systems())
    questions.extend(_gen_gagne_hierarchy())
    questions.extend(_gen_guidance_scenarios())
    return questions
