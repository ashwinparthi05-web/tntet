"""
TNTET Paper 2 Science Question Bank (Samacheer Kalvi Classes 6-10).
Generates 400+ unique, bilingual (English + Tamil) MCQs evenly covering:
  - Physics (Conceptual + Python-computed numericals)
  - Chemistry (Conceptual + Python-computed numericals)
  - Biology (Conceptual & applied)
"""

from banks.common import make_mcq


def _add_batch(
    out: list[dict],
    chapter: str,
    tag: str,
    rows: list[tuple[str, str, str, str, list[tuple[str, str]], str, str]],
) -> None:
    """Append a batch of conceptual MCQs to `out`."""
    for q_en, q_ta, c_en, c_ta, dists, e_en, e_ta in rows:
        out.append(
            make_mcq(
                subject="Science",
                chapter=chapter,
                anticipated_tag=tag,
                q_en=q_en,
                q_ta=q_ta,
                correct_en=c_en,
                correct_ta=c_ta,
                distractors=dists,
                exp_en=e_en,
                exp_ta=e_ta,
            )
        )


def _physics_conceptual() -> list[dict]:
    qs: list[dict] = []

    # --- 1. Measurements, SI Units & Instruments ---
    _add_batch(
        qs,
        "Measurement",
        "Samacheer Kalvi Class 8 Science - Ch. 1: Measurement",
        [
            (
                "What is the SI unit of luminous intensity?",
                "ஒளிச்செறிவின் (Luminous intensity) SI அலகு என்ன?",
                "Candela (cd)",
                "கேண்டிலா (cd)",
                [
                    ("Lumen (lm)", "லூமென் (lm)"),
                    ("Lux (lx)", "லக்ஸ் (lx)"),
                    ("Mole (mol)", "மோல் (mol)"),
                ],
                "Luminous intensity is one of the seven fundamental SI quantities, measured in candela (cd).",
                "ஒளிச்செறிவு என்பது ஏழு அடிப்படை SI அளவுகளில் ஒன்றாகும்; இதன் அலகு கேண்டிலா (cd) ஆகும்.",
            ),
            (
                "Which SI base unit is used to measure the amount of substance?",
                "பொருளின் அளவை அளவிடப் பயன்படும் SI அடிப்படை அலகு எது?",
                "Mole (mol)",
                "மோல் (mol)",
                [
                    ("Kilogram (kg)", "கிலோகிராம் (kg)"),
                    ("Candela (cd)", "கேண்டிலா (cd)"),
                    ("Kelvin (K)", "கெல்வின் (K)"),
                ],
                "The amount of substance containing $6.023 \\times 10^{23}$ elementary entities is measured in mole (mol).",
                "$6.023 \\times 10^{23}$ துகள்களைக் கொண்ட பொருளின் அளவு மோல் (mol) என்ற அலகால் அளக்கப்படுகிறது.",
            ),
            (
                "What is the SI unit of plane angle and solid angle respectively?",
                "தளக்கோணம் மற்றும் திண்மக்கோணத்தின் SI அலகுகள் முறையே யாவை?",
                "Radian and Steradian",
                "ரேடியன் மற்றும் ஸ்டிரேடியன்",
                [
                    ("Degree and Radian", "டிகிரி மற்றும் ரேடியன்"),
                    ("Steradian and Radian", "ஸ்டிரேடியன் மற்றும் ரேடியன்"),
                    ("Degree and Steradian", "டிகிரி மற்றும் ஸ்டிரேடியன்"),
                ],
                "Plane angle is measured in radian (rad) and solid angle is measured in steradian (sr).",
                "தளக்கோணம் ரேடியன் (rad) அலகிலும், திண்மக்கோணம் ஸ்டிரேடியன் (sr) அலகிலும் அளக்கப்படுகிறது.",
            ),
            (
                "Which instrument is used to measure the diameter of a thin wire with an accuracy of $0.01\\text{ mm}$?",
                "$0.01\\text{ mm}$ துல்லியத்துடன் மெல்லிய கம்பியின் விட்டத்தை அளவிடப் பயன்படும் கருவி எது?",
                "Screw gauge",
                "திருகு அளவி (Screw gauge)",
                [
                    ("Vernier caliper", "வெர்னியர் அளவி"),
                    ("Metre scale", "மீட்டர் அளவுகோல்"),
                    ("Spherometer", "கோளமானி"),
                ],
                "A screw gauge has a least count of $0.01\\text{ mm}$ and is ideal for measuring thin wires and sheets.",
                "திருகு அளவியின் மீச்சிற்றளவு $0.01\\text{ mm}$ ஆகும்; இது மெல்லிய கம்பிகளின் விட்டத்தை அளவிடப் பயன்படுகிறது.",
            ),
            (
                "What is the least count of a standard Vernier caliper?",
                "சாதாரண வெர்னியர் அளவியின் மீச்சிற்றளவு (Least count) என்ன?",
                "$0.01\\text{ cm}$ ($0.1\\text{ mm}$)",
                "$0.01\\text{ செ.மீ}$ ($0.1\\text{ மி.மீ}$)",
                [
                    ("$0.001\\text{ cm}$", "$0.001\\text{ செ.மீ}$"),
                    ("$0.1\\text{ cm}$", "$0.1\\text{ செ.மீ}$"),
                    ("$1\\text{ mm}$", "$1\\text{ மி.மீ}$"),
                ],
                "A standard Vernier caliper divides 1 mm into 10 parts, giving a least count of $0.1\\text{ mm} = 0.01\\text{ cm}$.",
                "வெர்னியர் அளவி $1\\text{ மி.மீ}$ ஐ 10 பிரிவுகளாகப் பிரிப்பதால் மீச்சிற்றளவு $0.1\\text{ மி.மீ} = 0.01\\text{ செ.மீ}$ ஆகும்.",
            ),
            (
                "One light-year is a unit of which physical quantity?",
                "ஒரு ஒளி ஆண்டு என்பது எந்த இயற்பியல் அளவின் அலகு?",
                "Distance",
                "தொலைவு",
                [
                    ("Time", "காலம்"),
                    ("Speed of light", "ஒளியின் வேகம்"),
                    ("Luminous flux", "ஒளிப்பாயம்"),
                ],
                "One light-year is the distance travelled by light in vacuum in one year ($\\approx 9.46 \\times 10^{15}\\text{ m}$).",
                "வெற்றிடத்தில் ஒளி ஓராண்டில் கடக்கும் தொலைவு ஒரு ஒளி ஆண்டு ($\\approx 9.46 \\times 10^{15}\\text{ மீ}$) எனப்படும்.",
            ),
            (
                "Which instrument is used to measure atmospheric pressure?",
                "வளிமண்டல அழுத்தத்தை அளவிடப் பயன்படும் கருவி எது?",
                "Barometer",
                "பாரமானி (Barometer)",
                [
                    ("Hydrometer", "திரவமானி"),
                    ("Hygrometer", "ஈரப்பதமானி"),
                    ("Anemometer", "காற்றுவேகமானி"),
                ],
                "A barometer (mercury or aneroid) measures atmospheric pressure; hygrometer measures humidity.",
                "பாரமானி வளிமண்டல அழுத்தத்தை அளவிடுகிறது; ஈரப்பதமானி காற்றின் ஈரப்பதத்தை அளவிடுகிறது.",
            ),
            (
                "Which instrument is used to determine the relative density of liquids?",
                "திரவங்களின் ஒப்படர்த்தியைக் கண்டறியப் பயன்படும் கருவி எது?",
                "Hydrometer",
                "திரவமானி (Hydrometer)",
                [
                    ("Hygrometer", "ஈரப்பதமானி"),
                    ("Manometer", "அழுத்தமானி"),
                    ("Pyrometer", "உயர் வெப்பநிலைமானி"),
                ],
                "A hydrometer works on the principle of flotation (Archimedes' principle) to measure liquid relative density.",
                "ஆர்க்கிமிடிஸ் தத்துவத்தின் அடிப்படையில் திரவங்களின் ஒப்படர்த்தியை அளவிட திரவமானி பயன்படுகிறது.",
            ),
            (
                "One Astronomical Unit (AU) is approximately equal to:",
                "ஒரு வானியல் அலகு (AU) என்பது தோராயமாக எதற்குச் சமம்?",
                "$1.496 \\times 10^{11}\\text{ m}$",
                "$1.496 \\times 10^{11}\\text{ மீ}$",
                [
                    ("$9.46 \\times 10^{15}\\text{ m}$", "$9.46 \\times 10^{15}\\text{ மீ}$"),
                    ("$3.08 \\times 10^{16}\\text{ m}$", "$3.08 \\times 10^{16}\\text{ மீ}$"),
                    ("$3.0 \\times 10^{8}\\text{ m}$", "$3.0 \\times 10^{8}\\text{ மீ}$"),
                ],
                "1 AU is the mean distance between the Earth and the Sun, equal to $1.496 \\times 10^{11}\\text{ m}$.",
                "பூமிக்கும் சூரியனுக்கும் இடையிலான சராசரித் தொலைவு 1 வானியல் அலகு ($1.496 \\times 10^{11}\\text{ மீ}$) ஆகும்.",
            ),
            (
                "Which of the following is a vector quantity?",
                "கீழ்க்கண்டவற்றுள் எது வெக்டர் அளவு?",
                "Momentum",
                "உந்தம் (Momentum)",
                [
                    ("Mass", "நிறை"),
                    ("Speed", "வேகம்"),
                    ("Energy", "ஆற்றல்"),
                ],
                "Momentum ($\\vec{p} = m\\vec{v}$) has both magnitude and direction, making it a vector quantity.",
                "உந்தம் ($\\vec{p} = m\\vec{v}$) எண்மதிப்பு மற்றும் திசை ஆகிய இரண்டையும் கொண்டிருப்பதால் இது ஒரு வெக்டர் அளவு.",
            ),
        ],
    )

    # --- 2. Force, Motion, Newton's Laws & Gravitation ---
    _add_batch(
        qs,
        "Laws of Motion",
        "Samacheer Kalvi Class 10 Science - Ch. 1: Laws of Motion",
        [
            (
                "Newton's first law of motion is also known as the:",
                "நியூட்டனின் முதல் இயக்க விதி எவ்வாறு அழைக்கப்படுகிறது?",
                "Law of Inertia",
                "நிலைம விதி (Law of Inertia)",
                [
                    ("Law of Momentum", "உந்த விதி"),
                    ("Law of Conservation of Energy", "ஆற்றல் அழிவின்மை விதி"),
                    ("Law of Gravitation", "ஈர்ப்பு விதி"),
                ],
                "Newton's first law defines inertia: a body remains at rest or in uniform motion unless acted on by an external force.",
                "புறவிசை செயல்படாத வரை ஒரு பொருள் தன் ஓய்வு அல்லது இயக்க நிலையிலேயே இருக்கும் என்பதால் இது நிலைம விதி எனப்படுகிறது.",
            ),
            (
                "A passenger in a moving bus leans forward when brakes are suddenly applied due to:",
                "ஓடும் பேருந்தில் திடீரென பிரேக் போடும்போது பயணி முன்னோக்கிச் சாயக் காரணம்:",
                "Inertia of motion",
                "இயக்கத்திற்கான நிலைமம்",
                [
                    ("Inertia of rest", "ஓய்விற்கான நிலைமம்"),
                    ("Inertia of direction", "திசைக்கான நிலைமம்"),
                    ("Centrifugal force", "மையவிலக்கு விசை"),
                ],
                "The lower body stops with the bus while the upper body tends to continue moving due to inertia of motion.",
                "பேருந்து நின்றாலும் பயணியின் உடலின் மேற்பகுதி இயக்கத்திற்கான நிலைமத்தால் தொடர்ந்து முன்னோக்கிச் செல்ல முயல்கிறது.",
            ),
            (
                "Rocket propulsion works on the principle of:",
                "ராக்கெட் ஏவுதல் எந்தத் தத்துவத்தின் அடிப்படையில் செயல்படுகிறது?",
                "Newton's third law and conservation of linear momentum",
                "நியூட்டனின் மூன்றாம் விதி மற்றும் நேர்க்கோட்டு உந்த அழிவின்மை விதி",
                [
                    ("Newton's first law only", "நியூட்டனின் முதல் விதி மட்டும்"),
                    ("Archimedes' principle", "ஆர்க்கிமிடிஸ் தத்துவம்"),
                    ("Pascal's law", "பாஸ்கல் விதி"),
                ],
                "Exhaust gases expelled backward exert an equal and opposite forward thrust on the rocket, conserving linear momentum.",
                "வாயுக்கள் பின்னோக்கி வெளியேற்றப்படும்போது அதற்குச் சமமான எதிர்விசை ராக்கெட்டை முன்னோக்கித் தள்ளுகிறது; இது நேர்க்கோட்டு உந்த அழிவின்மை விதியாகும்.",
            ),
            (
                "What is the SI unit of impulse?",
                "கணத்தாக்கு விசையின் (Impulse) SI அலகு என்ன?",
                "$\\text{N}\\cdot\\text{s}$ or $\\text{kg}\\cdot\\text{m/s}$",
                "$\\text{N}\\cdot\\text{s}$ அல்லது $\\text{kg}\\cdot\\text{m/s}$",
                [
                    ("$\\text{N/s}$", "$\\text{N/s}$"),
                    ("$\\text{kg}\\cdot\\text{m/s}^2$", "$\\text{kg}\\cdot\\text{m/s}^2$"),
                    ("$\\text{J/s}$", "$\\text{J/s}$"),
                ],
                "Impulse $J = F \\times t = \\Delta p$, so its SI unit is $\\text{N}\\cdot\\text{s}$ (equivalent to $\\text{kg}\\cdot\\text{m/s}$).",
                "கணத்தாக்கு $J = F \\times t = \\Delta p$ என்பதால் இதன் SI அலகு $\\text{N}\\cdot\\text{s}$ (அல்லது $\\text{kg}\\cdot\\text{m/s}$) ஆகும்.",
            ),
            (
                "A cricketer pulls his hands back while catching a fast ball in order to:",
                "கிரிக்கெட் வீரர் வேகமாக வரும் பந்தைப் பிடிக்கும்போது கையைப் பின்னோக்கி இழுப்பது எதற்காக?",
                "Increase the time of impact and reduce the force",
                "மோதல் நேரத்தை அதிகரித்து விசையைக் குறைக்க",
                [
                    ("Decrease the time of impact", "மோதல் நேரத்தைக் குறைக்க"),
                    ("Increase the momentum of the ball", "பந்தின் உந்தத்தை அதிகரிக்க"),
                    ("Increase the impulse on the hands", "கையின் மீதான கணத்தாக்கை அதிகரிக்க"),
                ],
                "Since $F = \\Delta p / \\Delta t$, increasing the stopping time $\\Delta t$ reduces the impulsive force $F$ on the palms.",
                "$F = \\Delta p / \\Delta t$ என்பதால் மோதல் நேரத்தை ($\\Delta t$) அதிகரிக்கும்போது கையில் செயல்படும் விசை ($F$) குறைகிறது.",
            ),
            (
                "What is the value of the universal gravitational constant $G$?",
                "அகில ஈர்ப்பியல் மாறிலி ($G$)-இன் மதிப்பு என்ன?",
                "$6.674 \\times 10^{-11}\\text{ N}\\cdot\\text{m}^2\\text{kg}^{-2}$",
                "$6.674 \\times 10^{-11}\\text{ N}\\cdot\\text{m}^2\\text{kg}^{-2}$",
                [
                    ("$9.8\\text{ m/s}^2$", "$9.8\\text{ m/s}^2$"),
                    ("$6.626 \\times 10^{-34}\\text{ J}\\cdot\\text{s}$", "$6.626 \\times 10^{-34}\\text{ J}\\cdot\\text{s}$"),
                    ("$1.6 \\times 10^{-19}\\text{ C}$", "$1.6 \\times 10^{-19}\\text{ C}$"),
                ],
                "Newton's law of gravitation gives $F = G\\frac{m_1 m_2}{r^2}$ with $G = 6.674 \\times 10^{-11}\\text{ N}\\cdot\\text{m}^2\\text{kg}^{-2}$.",
                "நியூட்டனின் ஈர்ப்பியல் விதி $F = G\\frac{m_1 m_2}{r^2}$ இல் $G = 6.674 \\times 10^{-11}\\text{ N}\\cdot\\text{m}^2\\text{kg}^{-2}$ ஆகும்.",
            ),
            (
                "Where on the Earth's surface is the acceleration due to gravity ($g$) maximum?",
                "பூமியின் மேற்பரப்பில் புவியீர்ப்பு முடுக்கம் ($g$) எங்கு அதிகபட்சமாக இருக்கும்?",
                "At the poles",
                "துருவப் பகுதிகளில்",
                [
                    ("At the equator", "நிலநடுக்கோட்டுப் பகுதியில்"),
                    ("At the centre of the Earth", "பூமியின் மையத்தில்"),
                    ("At the top of Mount Everest", "எவரெஸ்ட் சிகரத்தில்"),
                ],
                "Because the Earth is flattened at the poles, polar radius $R$ is smaller; since $g = GM/R^2$, $g$ is maximum at the poles.",
                "பூமி துருவங்களில் தட்டையாக இருப்பதால் ஆரம் $R$ குறைவு; $g = GM/R^2$ என்பதால் துருவங்களில் $g$ அதிகபட்சமாக உள்ளது.",
            ),
            (
                "What is the weight of an object at the centre of the Earth?",
                "பூமியின் மையத்தில் ஒரு பொருளின் எடை எவ்வளவு?",
                "Zero",
                "சுழி (Zero)",
                [
                    ("Infinite", "முடிவிலி"),
                    ("Same as on the surface", "மேற்பரப்பில் உள்ளதைப் போலவே"),
                    ("Half of its surface weight", "மேற்பரப்பு எடையில் பாதி"),
                ],
                "At the centre of the Earth, $g = 0$, so weight $W = mg = 0$ (though mass remains unchanged).",
                "பூமியின் மையத்தில் $g = 0$ என்பதால் எடை $W = mg = 0$ ஆகும்; ஆனால் நிறை மாறாது.",
            ),
            (
                "The acceleration due to gravity on the Moon is approximately what fraction of that on Earth?",
                "நிலவில் புவியீர்ப்பு முடுக்கம் பூமியின் ஈர்ப்பு முடுக்கத்தில் தோராயமாக எவ்வளவு பங்கு?",
                "$\\frac{1}{6}$",
                "$\\frac{1}{6}$ பங்கு",
                [
                    ("$\\frac{1}{2}$", "$\\frac{1}{2}$ பங்கு"),
                    ("$\\frac{1}{4}$", "$\\frac{1}{4}$ பங்கு"),
                    ("$\\frac{1}{10}$", "$\\frac{1}{10}$ பங்கு"),
                ],
                "$g_{\\text{moon}} \\approx 1.625\\text{ m/s}^2$, which is about $\\frac{1}{6}$ of $g_{\\text{earth}} = 9.8\\text{ m/s}^2$.",
                "நிலவின் ஈர்ப்பு முடுக்கம் சுமார் $1.625\\text{ m/s}^2$ ஆகும்; இது பூமியின் $g$-இல் $\\frac{1}{6}$ பங்காகும்.",
            ),
            (
                "In a uniform circular motion, which quantity remains constant while velocity changes?",
                "சீரான வட்ட இயக்கத்தில் திசைவேகம் மாறினாலும் மாறாமல் இருக்கும் அளவு எது?",
                "Speed",
                "வேகம் (Speed)",
                [
                    ("Velocity", "திசைவேகம்"),
                    ("Displacement", "இடப்பெயர்ச்சி"),
                    ("Linear momentum", "நேர்க்கோட்டு உந்தம்"),
                ],
                "In uniform circular motion, the magnitude of velocity (speed) is constant, while its direction continuously changes.",
                "சீரான வட்ட இயக்கத்தில் திசை தொடர்ந்து மாறுவதால் திசைவேகம் மாறும்; ஆனால் வேகம் (எண்மதிப்பு) மாறாது.",
            ),
        ],
    )

    # --- 3. Work, Energy, Power & Fluids ---
    _add_batch(
        qs,
        "Fluids",
        "Samacheer Kalvi Class 9 Science - Ch. 3: Fluids",
        [
            (
                "Hydraulic brakes and hydraulic lifts work on the principle of:",
                "நீரியல் தடுப்பிகள் (Hydraulic brakes) மற்றும் நீரியல் உயர்த்திகள் எந்த விதியின் அடிப்படையில் செயல்படுகின்றன?",
                "Pascal's law",
                "பாஸ்கல் விதி",
                [
                    ("Boyle's law", "பாயில் விதி"),
                    ("Hooke's law", "ஹூக் விதி"),
                    ("Charles's law", "சார்லஸ் விதி"),
                ],
                "Pascal's law states that pressure applied to an enclosed incompressible fluid is transmitted undiminished in all directions.",
                "மூடிய திரவத்தில் கொடுக்கப்படும் அழுத்தம் அனைத்துத் திசைகளிலும் சமமாகக் கடத்தப்படும் என்ற பாஸ்கல் விதிப்படி இவை செயல்படுகின்றன.",
            ),
            (
                "Why does a steel needle float on clean water when placed gently horizontally?",
                "எஃகு ஊசியை நீரின் மேற்பரப்பில் மெதுவாகக் கிடைமட்டமாக வைத்தால் மிதக்கக் காரணம் என்ன?",
                "Surface tension of water",
                "நீரின் பரப்பு இழுவிசை (Surface tension)",
                [
                    ("Viscosity of water", "நீரின் பாகியல் தன்மை"),
                    ("Density of steel is less than water", "எஃகின் அடர்த்தி நீரை விடக் குறைவு"),
                    ("Atmospheric pressure", "வளிமண்டல அழுத்தம்"),
                ],
                "Water molecules at the surface form an elastic stretched membrane due to surface tension, supporting the light needle.",
                "நீரின் மேற்பரப்பு மூலக்கூறுகளின் பரப்பு இழுவிசை ஒரு இழுக்கப்பட்ட சவ்வு போல் செயல்பட்டு ஊசியைத் தாங்குகிறது.",
            ),
            (
                "Why are rain drops spherical in shape?",
                "மழைத்துளிகள் கோள வடிவில் இருக்கக் காரணம் என்ன?",
                "Surface tension minimizes surface area",
                "பரப்பு இழுவிசை மேற்பரப்பளவைக் குறைப்பதால்",
                [
                    ("Gravitational pull", "புவியீர்ப்பு விசை"),
                    ("Air resistance", "காற்றுத் தடை"),
                    ("Buoyant force", "மிதப்பு விசை"),
                ],
                "For a given volume, a sphere has the minimum surface area; surface tension pulls liquid droplets into spheres.",
                "கொடுக்கப்பட்ட கன அளவிற்கு கோளமே குறைந்த மேற்பரப்பளவைக் கொண்டிருப்பதால் பரப்பு இழுவிசை மழைத்துளிகளைக் கோளமாக்குகிறது.",
            ),
            (
                "According to Archimedes' principle, the upward buoyant force on an immersed body equals:",
                "ஆர்க்கிமிடிஸ் தத்துவத்தின்படி, திரவத்தில் மூழ்கிய பொருளின் மீது செயல்படும் மிதப்பு விசை எதற்குச் சமம்?",
                "Weight of the fluid displaced by the body",
                "பொருளால் இடப்பெயர்ச்சி செய்யப்பட்ட திரவத்தின் எடைக்குச் சமம்",
                [
                    ("Weight of the body in air", "காற்றில் பொருளின் எடைக்குச் சமம்"),
                    ("Volume of the body", "பொருளின் கன அளவிற்குச் சமம்"),
                    ("Density of the body", "பொருளின் அடர்த்திக்குச் சமம்"),
                ],
                "Archimedes' principle states that upthrust (buoyant force) equals the weight of the displaced fluid.",
                "பொருள் இடப்பெயர்ச்சி செய்த திரவத்தின் எடைக்குச் சமமான மேல்நோக்கு மிதப்பு விசை செயல்படும் என்பதே ஆர்க்கிமிடிஸ் தத்துவம்.",
            ),
            (
                "The lifting of an aeroplane wing is explained by:",
                "விமானத்தின் இறக்கைகள் மேல்நோக்கி உயர்த்தப்படுவதை விளக்கும் தத்துவம் எது?",
                "Bernoulli's principle",
                "பெர்னௌலி தத்துவம்",
                [
                    ("Pascal's law", "பாஸ்கல் விதி"),
                    ("Archimedes' principle", "ஆர்க்கிமிடிஸ் தத்துவம்"),
                    ("Newton's law of cooling", "நியூட்டனின் குளிர்வு விதி"),
                ],
                "Air moves faster over the curved top of the wing, creating lower pressure above and higher pressure below (Bernoulli's theorem).",
                "இறக்கையின் மேற்புறத்தில் காற்று வேகமாகச் செல்வதால் அழுத்தம் குறைந்து, கீழ்ப்புற அதிக அழுத்தம் விமானத்தை உயர்த்துகிறது (பெர்னௌலி தத்துவம்).",
            ),
            (
                "What is the SI unit of pressure?",
                "அழுத்தத்தின் SI அலகு என்ன?",
                "Pascal ($\\text{N/m}^2$)",
                "பாஸ்கல் ($\\text{N/m}^2$)",
                [
                    ("Joule ($\\text{N}\\cdot\\text{m}$)", "ஜூல் ($\\text{N}\\cdot\\text{m}$)"),
                    ("Watt ($\\text{J/s}$)", "வாட் ($\\text{J/s}$)"),
                    ("Newton ($\\text{kg}\\cdot\\text{m/s}^2$)", "நியூட்டன் ($\\text{kg}\\cdot\\text{m/s}^2$)"),
                ],
                "Pressure = Force / Area, so its SI unit is $\\text{N/m}^2$, called the Pascal (Pa).",
                "அழுத்தம் = விசை / பரப்பளவு; இதன் SI அலகு $\\text{N/m}^2$ அல்லது பாஸ்கல் (Pa) ஆகும்.",
            ),
            (
                "One horse power (1 HP) is equal to how many watts?",
                "ஒரு குதிரைத் திறன் (1 HP) என்பது எத்தனை வாட் (Watt) ஆகும்?",
                "$746\\text{ W}$",
                "$746\\text{ வாட்}$",
                [
                    ("$550\\text{ W}$", "$550\\text{ வாட்}$"),
                    ("$1000\\text{ W}$", "$1000\\text{ வாட்}$"),
                    ("$3600\\text{ W}$", "$3600\\text{ வாட்}$"),
                ],
                "1 mechanical horse power (HP) is defined as $746\\text{ W}$ ($746\\text{ J/s}$).",
                "ஒரு குதிரைத் திறன் (1 HP) என்பது $746\\text{ வாட்}$ ($746\\text{ J/s}$) ஆகும்.",
            ),
            (
                "When a body is thrown vertically upwards, at the highest point its:",
                "ஒரு பொருள் செங்குத்தாக மேல்நோக்கி எறியப்படும்போது, அதன் உச்சப் புள்ளியில்:",
                "Kinetic energy is zero and potential energy is maximum",
                "இயக்க ஆற்றல் சுழி மற்றும் நிலையாற்றல் அதிகபட்சம்",
                [
                    ("Kinetic energy is maximum and potential energy is zero", "இயக்க ஆற்றல் அதிகபட்சம் மற்றும் நிலையாற்றல் சுழி"),
                    ("Both kinetic and potential energies are zero", "இயக்க ஆற்றலும் நிலையாற்றலும் சுழி"),
                    ("Acceleration is zero", "முடுக்கம் சுழி"),
                ],
                "At the highest point, velocity becomes zero ($KE = 0$) while height is maximum ($PE = mgh$ is maximum); $g$ still acts downward.",
                "உச்சப் புள்ளியில் திசைவேகம் சுழியாவதால் இயக்க ஆற்றல் சுழியாகும்; உயரம் அதிகபட்சமாக இருப்பதால் நிலையாற்றல் அதிகபட்சமாக இருக்கும்.",
            ),
        ],
    )

    # --- 4. Heat & Thermodynamics ---
    _add_batch(
        qs,
        "Thermal Physics",
        "Samacheer Kalvi Class 10 Science - Ch. 3: Thermal Physics",
        [
            (
                "At what temperature do the Celsius and Fahrenheit scales read the exact same numerical value?",
                "எந்த வெப்பநிலையில் செல்சியஸ் மற்றும் ஃபாரன்ஹீட் அளவுகோல்கள் ஒரே எண்ணிக்கையைக் காட்டும்?",
                "$-40^\\circ$",
                "$-40^\\circ$",
                [
                    ("$0^\\circ$", "$0^\\circ$"),
                    ("$-273^\\circ$", "$-273^\\circ$"),
                    ("$32^\\circ$", "$32^\\circ$"),
                ],
                "Setting $C = F$ in $F = \\frac{9}{5}C + 32$ gives $C = -40$, so $-40^\\circ\\text{C} = -40^\\circ\\text{F}$.",
                "$F = \\frac{9}{5}C + 32$ இல் $C = F$ எனப் பிரதியிட $C = -40$ கிடைக்கும்; எனவே $-40^\\circ\\text{C} = -40^\\circ\\text{F}$.",
            ),
            (
                "What is the value of absolute zero on the Celsius scale?",
                "செல்சியஸ் அளவுகோலில் தனிச்சுழி வெப்பநிலையின் (Absolute zero) மதிப்பு என்ன?",
                "$-273.15^\\circ\\text{C}$",
                "$-273.15^\\circ\\text{C}$",
                [
                    ("$0^\\circ\\text{C}$", "$0^\\circ\\text{C}$"),
                    ("$-100^\\circ\\text{C}$", "$-100^\\circ\\text{C}$"),
                    ("$-40^\\circ\\text{C}$", "$-40^\\circ\\text{C}$"),
                ],
                "Absolute zero is $0\\text{ K}$, which corresponds to $-273.15^\\circ\\text{C}$, where molecular thermal motion theoretically ceases.",
                "தனிச்சுழி வெப்பநிலை $0\\text{ K}$ என்பது $-273.15^\\circ\\text{C}$ ஆகும்.",
            ),
            (
                "By which mode of heat transfer does heat from the Sun reach the Earth?",
                "சூரியனிலிருந்து வெப்பம் பூமியை எந்த வெப்பப் பரிமாற்ற முறையில் வந்தடைகிறது?",
                "Radiation",
                "வெப்பக் கதிர்வீச்சு (Radiation)",
                [
                    ("Conduction", "வெப்பக் கடத்தல்"),
                    ("Convection", "வெப்பச் சலனம்"),
                    ("Advection", "கிடைமட்டக் கடத்தல்"),
                ],
                "Radiation does not require a material medium and travels through the vacuum of space as electromagnetic waves.",
                "வெப்பக் கதிர்வீச்சுக்கு ஊடகம் தேவையில்லை; இது விண்வெளியின் வெற்றிடத்தின் வழியாக பூமியை வந்தடைகிறது.",
            ),
            (
                "Sea breeze and land breeze occur primarily due to:",
                "கடல் காற்று மற்றும் நிலக் காற்று வீசுவதற்கு முக்கியக் காரணம்:",
                "Convection",
                "வெப்பச் சலனம் (Convection)",
                [
                    ("Conduction", "வெப்பக் கடத்தல்"),
                    ("Radiation", "வெப்பக் கதிர்வீச்சு"),
                    ("Sublimation", "பதங்கமாதல்"),
                ],
                "Unequal heating of land and sea causes warm air to rise and cooler air to move in, forming convection currents.",
                "நிலமும் கடலும் சமமற்ற முறையில் வெப்பமடைவதால் உருவாகும் வெப்பச் சலன ஓட்டங்களே கடல் மற்றும் நிலக் காற்றை உருவாக்குகின்றன.",
            ),
            (
                "Water has its maximum density at which temperature?",
                "நீரின் அடர்த்தி எந்த வெப்பநிலையில் அதிகபட்சமாக இருக்கும்?",
                "$4^\\circ\\text{C}$",
                "$4^\\circ\\text{C}$",
                [
                    ("$0^\\circ\\text{C}$", "$0^\\circ\\text{C}$"),
                    ("$100^\\circ\\text{C}$", "$100^\\circ\\text{C}$"),
                    ("$-4^\\circ\\text{C}$", "$-4^\\circ\\text{C}$"),
                ],
                "Due to anomalous expansion of water, its volume is minimum and density is maximum ($1000\\text{ kg/m}^3$) at $4^\\circ\\text{C}$.",
                "நீரின் முரண்பட்ட விரிவின் காரணமாக $4^\\circ\\text{C}$ வெப்பநிலையில் நீரின் அடர்த்தி அதிகபட்சமாக ($1000\\text{ kg/m}^3$) இருக்கும்.",
            ),
            (
                "Which substance has the highest specific heat capacity among common liquids, making it an ideal coolant?",
                "பொதுவான திரவங்களில் அதிக தன்வெப்ப ஏற்புத்திறன் கொண்டதால் குளிர்விப்பானாகப் பயன்படும் பொருள் எது?",
                "Water ($4186\\text{ J kg}^{-1}\\text{K}^{-1}$)",
                "நீர் ($4186\\text{ J kg}^{-1}\\text{K}^{-1}$)",
                [
                    ("Mercury", "பாதரசம்"),
                    ("Kerosene", "மண்ணெண்ணெய்"),
                    ("Alcohol", "ஆல்கஹால்"),
                ],
                "Water has a very high specific heat capacity ($4186\\text{ J kg}^{-1}\\text{K}^{-1}$), so it absorbs large heat with small temperature rise.",
                "நீரின் தன்வெப்ப ஏற்புத்திறன் ($4186\\text{ J kg}^{-1}\\text{K}^{-1}$) மிக அதிகம் என்பதால் அது சிறந்த குளிர்விப்பானாகப் பயன்படுகிறது.",
            ),
            (
                "Why do steam burns cause more severe injury than boiling water at $100^\\circ\\text{C}$?",
                "$100^\\circ\\text{C}$ கொதிநீரை விட அதே வெப்பநிலையிலுள்ள நீராவி அதிகக் காயத்தை ஏற்படுத்துவது ஏன்?",
                "Steam possesses extra latent heat of vaporization",
                "நீராவி கூடுதலாக ஆவியாதலின் உள்ளுறை வெப்பத்தைக் கொண்டுள்ளது",
                [
                    ("Steam has a higher temperature than $100^\\circ\\text{C}$", "நீராவியின் வெப்பநிலை $100^\\circ\\text{C}$ ஐ விட அதிகம்"),
                    ("Steam is denser than water", "நீராவியின் அடர்த்தி நீரை விட அதிகம்"),
                    ("Water has higher specific heat than steam", "நீரின் தன்வெப்ப ஏற்புத்திறன் அதிகம்"),
                ],
                "Each gram of steam at $100^\\circ\\text{C}$ releases an extra $540\\text{ cal}$ ($2260\\text{ J}$) of latent heat of vaporization upon condensing.",
                "$100^\\circ\\text{C}$ நீராவி குளிரும்போது ஒரு கிராமுக்குக் கூடுதலாக $540\\text{ கலோரி}$ உள்ளுறை வெப்பத்தை வெளியிடுகிறது.",
            ),
            (
                "According to Boyle's law, at constant temperature, the pressure of a fixed mass of gas is:",
                "பாயில் விதியின்படி, மாறா வெப்பநிலையில் ஒரு குறிப்பிட்ட நிறை வாயுவின் அழுத்தம்:",
                "Inversely proportional to its volume ($PV = \\text{constant}$)",
                "அதன் கன அளவிற்கு எதிர் விகிதத்தில் இருக்கும் ($PV = \\text{மாறிலி}$)",
                [
                    ("Directly proportional to its volume", "அதன் கன அளவிற்கு நேர் விகிதத்தில் இருக்கும்"),
                    ("Independent of its volume", "கன அளவைச் சார்ந்திராது"),
                    ("Proportional to the square of its volume", "கன அளவின் வர்க்கத்திற்கு நேர் விகிதத்தில் இருக்கும்"),
                ],
                "Boyle's law states that at constant temperature $T$, $P \\propto \\frac{1}{V}$, i.e., $PV = \\text{constant}$.",
                "மாறா வெப்பநிலையில் வாயுவின் அழுத்தம் அதன் கன அளவிற்கு எதிர் விகிதத்தில் இருக்கும் ($PV = \\text{மாறிலி}$).",
            ),
        ],
    )

    # --- 5. Optics ---
    _add_batch(
        qs,
        "Optics",
        "Samacheer Kalvi Class 10 Science - Ch. 2: Optics",
        [
            (
                "Which type of mirror is used as a rear-view mirror in vehicles?",
                "வாகனங்களில் பின்னோக்குக் கண்ணாடியாகப் (Rear-view mirror) பயன்படும் ஆடி எது?",
                "Convex mirror",
                "குவி ஆடி (Convex mirror)",
                [
                    ("Concave mirror", "குழி ஆடி"),
                    ("Plane mirror", "சமதள ஆடி"),
                    ("Parabolic mirror", "பரவளைய ஆடி"),
                ],
                "A convex mirror always forms a virtual, erect, and diminished image and provides a wide field of view.",
                "குவி ஆடி எப்போதும் மாயமான, நேரான, சிறிய பிம்பத்தையும் அகன்ற பார்வைப் புலத்தையும் தருவதால் பின்னோக்குக் கண்ணாடியாகப் பயன்படுகிறது.",
            ),
            (
                "Which mirror is used by dentists and in vehicle headlights?",
                "பல் மருத்துவர்கள் மற்றும் வாகன முகப்பு விளக்குகளில் பயன்படும் ஆடி எது?",
                "Concave mirror",
                "குழி ஆடி (Concave mirror)",
                [
                    ("Convex mirror", "குவி ஆடி"),
                    ("Plane mirror", "சமதள ஆடி"),
                    ("Cylindrical mirror", "உருளை ஆடி"),
                ],
                "A concave mirror produces a magnified erect image when the object is close (dentist) and a parallel beam when the bulb is at its focus (headlight).",
                "குழி ஆடி அருகிலுள்ள பொருளைப் பெரிதாக்கிக் காட்டும்; குவியத்தில் விளக்கு வைக்கும்போது இணை ஒளிக்கற்றையைத் தரும்.",
            ),
            (
                "Snell's law of refraction states that $\\frac{\\sin i}{\\sin r}$ is equal to:",
                "ஸ்நெல் ஒளிவிலகல் விதியின்படி $\\frac{\\sin i}{\\sin r}$ எதற்குச் சமம்?",
                "Refractive index of the second medium with respect to the first ($\\mu_{21}$)",
                "முதல் ஊடகத்தைப் பொறுத்து இரண்டாம் ஊடகத்தின் ஒளிவிலகல் எண் ($\\mu_{21}$)",
                [
                    ("Focal length of the lens", "லென்சின் குவியத்தொலைவு"),
                    ("Critical angle", "மாறுநிலைக் கோணம்"),
                    ("Wavelength of light", "ஒளியின் அலைநீளம்"),
                ],
                "Snell's law: $\\frac{\\sin i}{\\sin r} = \\frac{\\mu_2}{\\mu_1} = \\mu_{21}$, a constant for a given pair of media.",
                "ஸ்நெல் விதிப்படி $\\frac{\\sin i}{\\sin r} = \\frac{\\mu_2}{\\mu_1}$, இது கொடுக்கப்பட்ட இரு ஊடகங்களுக்கு மாறிலி ஆகும்.",
            ),
            (
                "The sparkling of a diamond and transmission of signals in optical fibres are due to:",
                "வைரம் மின்னுவதற்கும், ஒளியிழைக் கம்பிகளில் (Optical fibres) சமிக்கை செல்வதற்கும் காரணமான நிகழ்வு எது?",
                "Total internal reflection",
                "முழு அக எதிரொளிப்பு (Total internal reflection)",
                [
                    ("Diffraction", "விளிம்பு விளைவு"),
                    ("Polarization", "தளவிளைவு"),
                    ("Rayleigh scattering", "ராலே சிதறல்"),
                ],
                "When light travels from a denser to a rarer medium at an angle greater than the critical angle, total internal reflection occurs.",
                "அடர்மிகு ஊடகத்திலிருந்து அடர்குறை ஊடகத்திற்கு மாறுநிலைக் கோணத்தை விட அதிக கோணத்தில் ஒளி செல்லும்போது முழு அக எதிரொளிப்பு நிகழ்கிறது.",
            ),
            (
                "Which lens is used to correct Myopia (short-sightedness)?",
                "கிட்டப்பார்வை (Myopia) குறைபாட்டைச் சரிசெய்யப் பயன்படும் லென்ஸ் எது?",
                "Concave lens",
                "குழி லென்ஸ் (Concave lens)",
                [
                    ("Convex lens", "குவி லென்ஸ்"),
                    ("Bifocal lens", "இருகுவிய லென்ஸ்"),
                    ("Cylindrical lens", "உருளை லென்ஸ்"),
                ],
                "In myopia, distant images form in front of the retina; a diverging (concave) lens shifts the image back onto the retina.",
                "கிட்டப்பார்வையில் பிம்பம் விழித்திரைக்கு முன்பாக விழும்; விரிக்கும் குழி லென்ஸ் பிம்பத்தை விழித்திரையில் விழச் செய்கிறது.",
            ),
            (
                "Which lens is used to correct Hypermetropia (long-sightedness)?",
                "தூரப்பார்வை (Hypermetropia) குறைபாட்டைச் சரிசெய்யப் பயன்படும் லென்ஸ் எது?",
                "Convex lens",
                "குவி லென்ஸ் (Convex lens)",
                [
                    ("Concave lens", "குழி லென்ஸ்"),
                    ("Plane glass", "சமதளக் கண்ணாடி"),
                    ("Cylindrical lens", "உருளை லென்ஸ்"),
                ],
                "In hypermetropia, near images form behind the retina; a converging (convex) lens brings the focus forward onto the retina.",
                "தூரப்பார்வையில் பிம்பம் விழித்திரைக்குப் பின்புறம் விழும்; குவிக்கும் குவி லென்ஸ் பிம்பத்தை விழித்திரையில் விழச் செய்கிறது.",
            ),
            (
                "Presbyopia (age-related loss of accommodation) is corrected using:",
                "வயது முதிர்வால் ஏற்படும் விழி ஏற்பமைவுத் திறன் குறைபாடு (Presbyopia) எவ்வாறு சரிசெய்யப்படுகிறது?",
                "Bifocal lens",
                "இருகுவிய லென்ஸ் (Bifocal lens)",
                [
                    ("Concave lens only", "குழி லென்ஸ் மட்டும்"),
                    ("Convex lens only", "குவி லென்ஸ் மட்டும்"),
                    ("Prism", "முப்பட்டகம்"),
                ],
                "A bifocal lens has a concave upper part for distant vision and a convex lower part for near reading.",
                "இருகுவிய லென்சில் மேற்பகுதி குழி லென்சாகவும் (தூரப்பார்வைக்கு), கீழ்ப்பகுதி குவி லென்சாகவும் (அருகில் படிக்க) அமைக்கப்படும்.",
            ),
            (
                "Astigmatism is corrected by using which type of lens?",
                "பார்வைச் சிதறல் குறைபாட்டை (Astigmatism) சரிசெய்யப் பயன்படும் லென்ஸ் எது?",
                "Cylindrical lens",
                "உருளை லென்ஸ் (Cylindrical lens)",
                [
                    ("Bifocal lens", "இருகுவிய லென்ஸ்"),
                    ("Concave mirror", "குழி ஆடி"),
                    ("Spherical convex lens", "கோளக் குவி லென்ஸ்"),
                ],
                "Astigmatism arises from uneven corneal curvature and is corrected using cylindrical lenses.",
                "கார்னியாவின் சீரற்ற வளைவால் ஏற்படும் பார்வைச் சிதறலை உருளை லென்ஸ் மூலம் சரிசெய்யலாம்.",
            ),
            (
                "Why does the sky appear blue during the day?",
                "பகலில் வானம் நீல நிறமாகத் தோன்றுவதற்குக் காரணம் என்ன?",
                "Rayleigh scattering of shorter wavelength blue light",
                "குறைந்த அலைநீளம் கொண்ட நீல ஒளியின் ராலே சிதறல்",
                [
                    ("Mie scattering", "மீ சிதறல்"),
                    ("Total internal reflection", "முழு அக எதிரொளிப்பு"),
                    ("Dispersion by clouds", "மேகங்களால் ஏற்படும் நிறப்பிரிகை"),
                ],
                "By Rayleigh's law ($I \\propto \\frac{1}{\\lambda^4}$), shorter-wavelength blue light is scattered much more than red light by air molecules.",
                "ராலே சிதறல் விதிப்படி ($I \\propto \\frac{1}{\\lambda^4}$) குறைந்த அலைநீள நீல ஒளி அதிகமாகச் சிதறடிக்கப்படுவதால் வானம் நீலமாகத் தோன்றுகிறது.",
            ),
            (
                "Why are danger signals and traffic stop lights red in colour?",
                "அபாய எச்சரிக்கை விளக்குகள் சிவப்பு நிறத்தில் இருப்பது ஏன்?",
                "Red has the longest wavelength and is scattered the least",
                "சிவப்பு மிக நீண்ட அலைநீளம் கொண்டதால் மிகக் குறைவாகவே சிதறடிக்கப்படும்",
                [
                    ("Red has the shortest wavelength", "சிவப்பு மிகக் குறைந்த அலைநீளம் கொண்டது"),
                    ("Red is absorbed by fog", "சிவப்பு மூடுபனியால் உறிஞ்சப்படும்"),
                    ("Red has the highest frequency", "சிவப்பு அதிக அதிர்வெண் கொண்டது"),
                ],
                "Red light has the longest visible wavelength ($\\approx 700\\text{ nm}$), so it suffers minimum scattering and is visible from afar.",
                "சிவப்பு ஒளி நீண்ட அலைநீளம் கொண்டதால் மிகக் குறைவாகச் சிதறடிக்கப்பட்டு நீண்ட தொலைவிலிருந்தும் தெளிவாகத் தெரியும்.",
            ),
            (
                "During dispersion of white light through a glass prism, which colour deviates the most?",
                "கண்ணாடி முப்பட்டகத்தின் வழியே வெள்ளொளி நிறப்பிரிகை அடையும்போது அதிக விலகல் அடையும் நிறம் எது?",
                "Violet",
                "ஊதா (Violet)",
                [
                    ("Red", "சிவப்பு"),
                    ("Yellow", "மஞ்சள்"),
                    ("Green", "பச்சை"),
                ],
                "Violet has the shortest wavelength and highest refractive index in glass, so it bends (deviates) the most; red deviates the least.",
                "ஊதா நிறம் குறைந்த அலைநீளமும் அதிக ஒளிவிலகல் எண்ணும் கொண்டதால் அதிக விலகல் அடைகிறது; சிவப்பு மிகக் குறைவாக விலகும்.",
            ),
            (
                "What is the SI unit of power of a lens?",
                "லென்சின் திறனின் (Power of a lens) SI அலகு என்ன?",
                "Dioptre (D)",
                "டையாப்டர் (D)",
                [
                    ("Metre (m)", "மீட்டர் (m)"),
                    ("Watt (W)", "வாட் (W)"),
                    ("Candela (cd)", "கேண்டிலா (cd)"),
                ],
                "Power of a lens $P = \\frac{1}{f(\\text{in m})}$, measured in dioptre ($\\text{D} = \\text{m}^{-1}$).",
                "லென்சின் திறன் $P = \\frac{1}{f(\\text{மீட்டரில்})}$; இதன் SI அலகு டையாப்டர் ($\\text{D} = \\text{m}^{-1}$) ஆகும்.",
            ),
            (
                "What is the least distance of distinct vision for a normal human eye?",
                "சாதாரண மனிதக் கண்ணின் தெளிவுறு காட்சியின் மீச்சிறு தொலைவு எவ்வளவு?",
                "$25\\text{ cm}$",
                "$25\\text{ செ.மீ}$",
                [
                    ("$10\\text{ cm}$", "$10\\text{ செ.மீ}$"),
                    ("$50\\text{ cm}$", "$50\\text{ செ.மீ}$"),
                    ("$1\\text{ m}$", "$1\\text{ மீ}$"),
                ],
                "A healthy young adult eye can clearly focus objects down to $25\\text{ cm}$ without strain.",
                "சாதாரண மனிதக் கண்ணால் சிரமமின்றித் தெளிவாகப் பார்க்கக் கூடிய மிகக் குறைந்த தொலைவு $25\\text{ செ.மீ}$ ஆகும்.",
            ),
        ],
    )

    # --- 6. Electricity, Magnetism & Electromagnetism ---
    _add_batch(
        qs,
        "Electricity",
        "Samacheer Kalvi Class 10 Science - Ch. 4: Electricity",
        [
            (
                "Ohm's law states that at constant temperature, the current through a conductor is:",
                "ஓம் விதியின்படி, மாறா வெப்பநிலையில் கடத்தியின் வழியே பாயும் மின்னோட்டம்:",
                "Directly proportional to the potential difference across its ends ($V = IR$)",
                "அதன் முனைகளுக்கு இடையிலான மின்னழுத்த வேறுபாட்டிற்கு நேர் விகிதத்தில் இருக்கும் ($V = IR$)",
                [
                    ("Inversely proportional to the potential difference", "மின்னழுத்த வேறுபாட்டிற்கு எதிர் விகிதத்தில் இருக்கும்"),
                    ("Directly proportional to its resistance", "மின்தடைக்கு நேர் விகிதத்தில் இருக்கும்"),
                    ("Independent of voltage", "மின்னழுத்தத்தைச் சார்ந்திராது"),
                ],
                "Ohm's law: $I \\propto V$ at constant temperature, giving $V = IR$ where $R$ is resistance.",
                "மாறா வெப்பநிலையில் மின்னோட்டம் மின்னழுத்த வேறுபாட்டிற்கு நேர் விகிதத்தில் இருக்கும் ($V = IR$).",
            ),
            (
                "Which alloy is commonly used as the heating element in electric irons and toasters?",
                "மின் சலவைப் பெட்டி மற்றும் ரொட்டி சுடும் கருவிகளில் வெப்பமேற்றும் இழையாகப் பயன்படும் உலோகக் கலவை எது?",
                "Nichrome (Ni, Cr, Fe)",
                "நிக்ரோம் (Nichrome)",
                [
                    ("Tungsten", "டங்ஸ்டன்"),
                    ("Copper", "தாமிரம்"),
                    ("Solder", "பற்றாசு (Solder)"),
                ],
                "Nichrome has high resistivity, high melting point, and does not oxidize easily at high temperatures.",
                "நிக்ரோம் அதிக மின்தடை எண் மற்றும் அதிக உருகுநிலை கொண்டது; அதிக வெப்பத்தில் எளிதில் ஆக்ஸிஜனேற்றம் அடையாது.",
            ),
            (
                "A fuse wire is made of an alloy of lead and tin because it has:",
                "மின் உருகி (Fuse wire) ஈயம் மற்றும் வெள்ளீய உலோகக் கலவையால் செய்யப்படுவதன் காரணம்:",
                "High resistance and low melting point",
                "அதிக மின்தடை மற்றும் குறைந்த உருகுநிலை",
                [
                    ("Low resistance and high melting point", "குறைந்த மின்தடை மற்றும் அதிக உருகுநிலை"),
                    ("High resistance and high melting point", "அதிக மின்தடை மற்றும் அதிக உருகுநிலை"),
                    ("Low resistance and low melting point", "குறைந்த மின்தடை மற்றும் குறைந்த உருகுநிலை"),
                ],
                "During excess current, high resistance heats the fuse quickly and its low melting point breaks the circuit safely.",
                "அதிக மின்னோட்டம் பாயும்போது அதிக மின்தடையால் சூடாகி குறைந்த உருகுநிலையில் உருகி மின்சுற்றைத் துண்டிக்கும்.",
            ),
            (
                "How are household electrical appliances connected in domestic wiring?",
                "வீட்டு மின்சுற்றுகளில் மின்சாதனங்கள் எவ்வாறு இணைக்கப்படுகின்றன?",
                "In parallel",
                "பக்க இணைப்பில் (Parallel)",
                [
                    ("In series", "தொடர் இணைப்பில் (Series)"),
                    ("Alternating series and parallel", "மாறி மாறி தொடர் மற்றும் பக்க இணைப்பில்"),
                    ("In delta configuration", "டெல்டா இணைப்பில்"),
                ],
                "Parallel connection ensures each appliance receives the same $220\\text{ V}$ supply and operates independently.",
                "பக்க இணைப்பில் ஒவ்வொரு சாதனத்திற்கும் சமமான $220\\text{ V}$ மின்னழுத்தம் கிடைக்கும்; ஒன்றை அணைத்தாலும் மற்றவை இயங்கும்.",
            ),
            (
                "One kilowatt-hour ($1\\text{ kWh}$), the commercial unit of electrical energy, equals:",
                "மின் ஆற்றலின் வணிக அலகான ஒரு கிலோவாட் மணி ($1\\text{ kWh}$) எத்தனை ஜூலுக்குச் சமம்?",
                "$3.6 \\times 10^{6}\\text{ J}$",
                "$3.6 \\times 10^{6}\\text{ ஜூல்}$",
                [
                    ("$3.6 \\times 10^{3}\\text{ J}$", "$3.6 \\times 10^{3}\\text{ ஜூல்}$"),
                    ("$1000\\text{ J}$", "$1000\\text{ ஜூல்}$"),
                    ("$3.6 \\times 10^{9}\\text{ J}$", "$3.6 \\times 10^{9}\\text{ ஜூல்}$"),
                ],
                "$1\\text{ kWh} = 1000\\text{ W} \\times 3600\\text{ s} = 3.6 \\times 10^{6}\\text{ J}$.",
                "$1\\text{ kWh} = 1000\\text{ W} \\times 3600\\text{ வினாடி} = 3.6 \\times 10^{6}\\text{ ஜூல்}$.",
            ),
            (
                "Which rule gives the direction of force acting on a current-carrying conductor in a magnetic field (electric motor)?",
                "காந்தப்புலத்தில் உள்ள மின்னோட்டம் பாயும் கடத்தியின் மீது செயல்படும் விசையின் திசையை (மின்மோட்டார்) அறியும் விதி எது?",
                "Fleming's Left-Hand Rule",
                "ஃபிளெமிங்கின் இடது கை விதி",
                [
                    ("Fleming's Right-Hand Rule", "ஃபிளெமிங்கின் வலது கை விதி"),
                    ("Ohm's Law", "ஓம் விதி"),
                    ("Lenz's Law", "லென்ஸ் விதி"),
                ],
                "Fleming's Left-Hand Rule gives the direction of force/motion in an electric motor; Right-Hand Rule gives induced current in a generator.",
                "மின்மோட்டாரில் விசையின் திசையை அறிய ஃபிளெமிங்கின் இடது கை விதியும், மின்னியற்றியில் தூண்டப்பட்ட மின்னோட்டத்திற்கு வலது கை விதியும் பயன்படும்.",
            ),
            (
                "An electric generator converts:",
                "மின்னியற்றி (Electric generator) எந்த ஆற்றலை எந்த ஆற்றலாக மாற்றுகிறது?",
                "Mechanical energy into electrical energy",
                "இயந்திர ஆற்றலை மின் ஆற்றலாக",
                [
                    ("Electrical energy into mechanical energy", "மின் ஆற்றலை இயந்திர ஆற்றலாக"),
                    ("Chemical energy into electrical energy", "வேதி ஆற்றலை மின் ஆற்றலாக"),
                    ("Heat energy into electrical energy", "வெப்ப ஆற்றலை மின் ஆற்றலாக"),
                ],
                "An electric generator works on electromagnetic induction (Faraday's law) to convert mechanical energy into electrical energy.",
                "மின்காந்தத் தூண்டல் தத்துவத்தின்படி மின்னியற்றி இயந்திர ஆற்றலை மின் ஆற்றலாக மாற்றுகிறது.",
            ),
            (
                "What is the frequency of alternating current (AC) supplied to homes in India?",
                "இந்தியாவில் வீடுகளுக்கு வழங்கப்படும் மாறுதிசை மின்னோட்டத்தின் (AC) அதிர்வெண் என்ன?",
                "$50\\text{ Hz}$",
                "$50\\text{ ஹெர்ட்ஸ் (Hz)}$",
                [
                    ("$60\\text{ Hz}$", "$60\\text{ ஹெர்ட்ஸ்}$"),
                    ("$100\\text{ Hz}$", "$100\\text{ ஹெர்ட்ஸ்}$"),
                    ("$220\\text{ Hz}$", "$220\\text{ ஹெர்ட்ஸ்}$"),
                ],
                "Indian domestic AC supply is $220\\text{ V}$ at $50\\text{ Hz}$ (changing direction 100 times per second).",
                "இந்திய வீட்டு மின்விநியோகம் $220\\text{ V}$ மின்னழுத்தமும் $50\\text{ Hz}$ அதிர்வெண்ணும் கொண்டது.",
            ),
            (
                "A step-up transformer works on:",
                "ஏற்று மின்மாற்றி (Step-up transformer) எதில் செயல்படுகிறது?",
                "Alternating Current (AC) only",
                "மாறுதிசை மின்னோட்டத்தில் (AC) மட்டுமே",
                [
                    ("Direct Current (DC) only", "நேர்திசை மின்னோட்டத்தில் (DC) மட்டுமே"),
                    ("Both AC and DC", "AC மற்றும் DC இரண்டிலும்"),
                    ("Static electricity", "நிலை மின்சாரத்தில்"),
                ],
                "Transformers rely on mutual induction caused by a continuously changing magnetic flux, so they work only with AC.",
                "மின்மாற்றிகள் மாறும் காந்தப்பாயத்தால் ஏற்படும் பரிமாற்றுத் தூண்டலில் செயல்படுவதால் AC-இல் மட்டுமே வேலை செய்யும்.",
            ),
            (
                "Which material is preferred for making the core of an electromagnet?",
                "மின்காந்தத்தின் உள்ளகமாகப் (Core) பயன்படுத்த சிறந்த பொருள் எது?",
                "Soft iron",
                "தேனிரும்பு (Soft iron)",
                [
                    ("Steel", "எஃகு"),
                    ("Copper", "தாமிரம்"),
                    ("Aluminium", "அலுமினியம்"),
                ],
                "Soft iron has high magnetic permeability and low retentivity, so it magnetizes and demagnetizes rapidly.",
                "தேனிரும்பு எளிதில் காந்தமாகும் மற்றும் மின்னோட்டம் நிறுத்தியவுடன் காந்தத்தன்மையை இழக்கும் என்பதால் மின்காந்தத்திற்குச் சிறந்தது.",
            ),
            (
                "In an electric circuit, an ammeter and a voltmeter are connected respectively in:",
                "மின்சுற்றில் அம்மீட்டர் மற்றும் வோல்ட்மீட்டர் முறையே எவ்வாறு இணைக்கப்படுகின்றன?",
                "Series and Parallel",
                "தொடர் இணைப்பு மற்றும் பக்க இணைப்பு",
                [
                    ("Parallel and Series", "பக்க இணைப்பு மற்றும் தொடர் இணைப்பு"),
                    ("Both in Series", "இரண்டும் தொடர் இணைப்பில்"),
                    ("Both in Parallel", "இரண்டும் பக்க இணைப்பில்"),
                ],
                "An ammeter has very low resistance and is connected in series; a voltmeter has very high resistance and is connected in parallel.",
                "குறைந்த மின்தடை கொண்ட அம்மீட்டர் தொடர் இணைப்பிலும், அதிக மின்தடை கொண்ட வோல்ட்மீட்டர் பக்க இணைப்பிலும் இணைக்கப்படும்.",
            ),
            (
                "What is the SI unit of magnetic flux density (magnetic field strength $B$)?",
                "காந்தப்பாய அடர்த்தியின் (Magnetic field $B$) SI அலகு என்ன?",
                "Tesla (T)",
                "டெஸ்லா (T)",
                [
                    ("Weber (Wb)", "வெபர் (Wb)"),
                    ("Henry (H)", "ஹென்றி (H)"),
                    ("Farad (F)", "ஃபாரட் (F)"),
                ],
                "Magnetic flux is measured in Weber (Wb), while magnetic flux density ($B = \\Phi/A$) is measured in Tesla ($\\text{Wb/m}^2$).",
                "காந்தப்பாயம் வெபர் (Wb) அலகிலும், காந்தப்பாய அடர்த்தி ($B$) டெஸ்லா (T) அலகிலும் அளக்கப்படுகிறது.",
            ),
        ],
    )

    # --- 7. Sound & Acoustics ---
    _add_batch(
        qs,
        "Acoustics",
        "Samacheer Kalvi Class 10 Science - Ch. 5: Acoustics",
        [
            (
                "Sound waves in air are:",
                "காற்றில் பரவும் ஒலி அலைகள் என்பவை:",
                "Longitudinal mechanical waves",
                "நெட்டலைகள் (Longitudinal mechanical waves)",
                [
                    ("Transverse electromagnetic waves", "குறுக்கு மின்காந்த அலைகள்"),
                    ("Transverse mechanical waves", "குறுக்கு இயந்திர அலைகள்"),
                    ("Stationary light waves", "நிலை ஒளி அலைகள்"),
                ],
                "Sound requires a material medium and air particles vibrate parallel to the direction of wave propagation (longitudinal).",
                "ஒலி பரவ ஊடகம் தேவை; காற்றுத் துகள்கள் அலை பரவும் திசைக்கு இணையாக அதிர்வதால் ஒலி நெட்டலை ஆகும்.",
            ),
            (
                "In which medium does sound travel the fastest?",
                "எந்த ஊடகத்தில் ஒலி மிக வேகமாகப் பரவும்?",
                "Solids (e.g., steel)",
                "திடப்பொருட்கள் (எ.கா., எஃகு)",
                [
                    ("Liquids (e.g., water)", "திரவங்கள் (எ.கா., நீர்)"),
                    ("Gases (e.g., air)", "வாயுக்கள் (எ.கா., காற்று)"),
                    ("Vacuum", "வெற்றிடம்"),
                ],
                "Sound travels fastest in solids due to high elasticity and close packing of particles, slower in liquids, slowest in gases, and cannot travel in vacuum.",
                "துகள்கள் நெருக்கமாகவும் அதிக மீட்சித்தன்மையுடனும் உள்ள திடப்பொருட்களில் ஒலி மிக வேகமாகப் பரவும்; வெற்றிடத்தில் பரவாது.",
            ),
            (
                "What is the audible frequency range for a normal human ear?",
                "மனிதக் காதால் கேட்கக் கூடிய ஒலியின் அதிர்வெண் நெடுக்கம் என்ன?",
                "$20\\text{ Hz}$ to $20,000\\text{ Hz}$",
                "$20\\text{ Hz}$ முதல் $20,000\\text{ Hz}$ வரை",
                [
                    ("$0\\text{ Hz}$ to $20\\text{ Hz}$", "$0\\text{ Hz}$ முதல் $20\\text{ Hz}$ வரை"),
                    ("$20,000\\text{ Hz}$ to $100,000\\text{ Hz}$", "$20,000\\text{ Hz}$ முதல் $100,000\\text{ Hz}$ வரை"),
                    ("$200\\text{ Hz}$ to $2,000\\text{ Hz}$", "$200\\text{ Hz}$ முதல் $2,000\\text{ Hz}$ வரை"),
                ],
                "Humans hear $20\\text{ Hz}$–$20\\text{ kHz}$; below $20\\text{ Hz}$ is infrasonic and above $20\\text{ kHz}$ is ultrasonic.",
                "மனித செவி உணர் நெடுக்கம் $20\\text{ Hz}$–$20\\text{ kHz}$; $20\\text{ Hz}$-க்குக் கீழ் குற்றொலி, $20\\text{ kHz}$-க்கு மேல் மீயொலி.",
            ),
            (
                "What is the minimum distance required to hear a distinct echo in air at room temperature (speed of sound $\\approx 344\\text{ m/s}$)?",
                "அறை வெப்பநிலையில் (ஒலியின் வேகம் $\\approx 344\\text{ m/s}$) தெளிவான எதிரொலி கேட்கத் தேவையான குறைந்தபட்சத் தொலைவு என்ன?",
                "$17.2\\text{ m}$",
                "$17.2\\text{ மீ}$",
                [
                    ("$34.4\\text{ m}$", "$34.4\\text{ மீ}$"),
                    ("$8.6\\text{ m}$", "$8.6\\text{ மீ}$"),
                    ("$10\\text{ m}$", "$10\\text{ மீ}$"),
                ],
                "Persistence of hearing is $0.1\\text{ s}$, so minimum distance $d = \\frac{v \\times t}{2} = \\frac{344 \\times 0.1}{2} = 17.2\\text{ m}$.",
                "ஒலி நிலைத்திருக்கும் நேரம் $0.1\\text{ வி}$; எனவே குறைந்தபட்சத் தொலைவு $d = \\frac{344 \\times 0.1}{2} = 17.2\\text{ மீ}$.",
            ),
            (
                "The pitch of a sound depends on its _____, while loudness depends on its _____.",
                "ஒலியின் சுருதி (Pitch) எதனைச் சார்ந்தது? உரப்பு (Loudness) எதனைச் சார்ந்தது?",
                "Frequency; Amplitude",
                "அதிர்வெண்; வீச்சு (Amplitude)",
                [
                    ("Amplitude; Frequency", "வீச்சு; அதிர்வெண்"),
                    ("Velocity; Wavelength", "திசைவேகம்; அலைநீளம்"),
                    ("Timbre; Velocity", "தரம்; திசைவேகம்"),
                ],
                "Higher frequency produces a shriller pitch; larger amplitude produces a louder sound (measured in decibels, dB).",
                "அதிர்வெண் அதிகரித்தால் சுருதி அதிகரிக்கும்; வீச்சு அதிகரித்தால் ஒலியின் உரப்பு (டெசிபல்) அதிகரிக்கும்.",
            ),
            (
                "SONAR (Sound Navigation and Ranging) uses which type of waves to measure ocean depth?",
                "கடலின் ஆழத்தை அளவிடப் பயன்படும் சோனார் (SONAR) கருவியில் எந்த அலைகள் பயன்படுகின்றன?",
                "Ultrasonic waves",
                "மீயொலி அலைகள் (Ultrasonic waves)",
                [
                    ("Infrasonic waves", "குற்றொலி அலைகள்"),
                    ("Radio waves", "ரேடியோ அலைகள்"),
                    ("X-rays", "எக்ஸ்-கதிர்கள்"),
                ],
                "SONAR emits high-frequency ultrasonic waves ($>20\\text{ kHz}$) that penetrate water well and reflect off the seabed.",
                "சோனார் கருவி $20\\text{ kHz}$-க்கு மேற்பட்ட மீயொலி அலைகளை அனுப்பி அவற்றின் எதிரொலி மூலம் கடல் ஆழத்தைக் கணக்கிடுகிறது.",
            ),
            (
                "The apparent change in frequency of sound when the source or observer is in relative motion is called:",
                "ஒலி மூலத்திற்கும் கேட்பவருக்கும் இடையே சார்பு இயக்கம் உள்ளபோது தோன்றும் அதிர்வெண் மாற்றம் எவ்வாறு அழைக்கப்படுகிறது?",
                "Doppler effect",
                "டாப்ளர் விளைவு (Doppler effect)",
                [
                    ("Tyndall effect", "டிண்டால் விளைவு"),
                    ("Raman effect", "ராமன் விளைவு"),
                    ("Photoelectric effect", "ஒளிமின் விளைவு"),
                ],
                "When a siren approaches an observer, apparent frequency increases; as it recedes, apparent frequency decreases (Doppler effect).",
                "ஒலி மூலம் அருகில் வரும்போது அதிர்வெண் அதிகரிப்பதாகவும், விலகிச் செல்லும்போது குறைவதாகவும் தோன்றுவது டாப்ளர் விளைவு ஆகும்.",
            ),
        ],
    )

    # --- 8. Nuclear Physics & Space ---
    _add_batch(
        qs,
        "Nuclear Physics",
        "Samacheer Kalvi Class 10 Science - Ch. 6: Nuclear Physics",
        [
            (
                "Who discovered natural radioactivity in uranium salts in 1896?",
                "1896-இல் யுரேனியம் உப்புகளில் இயற்கைக் கதிரியக்கத்தைக் கண்டறிந்தவர் யார்?",
                "Henri Becquerel",
                "ஹென்றி பெக்கோரல்",
                [
                    ("Marie Curie", "மேரி கியூரி"),
                    ("Ernest Rutherford", "எர்னஸ்ட் ரூதர்ஃபோர்டு"),
                    ("Otto Hahn", "ஓட்டோ ஹான்"),
                ],
                "Henri Becquerel discovered natural radioactivity in 1896; the SI unit of radioactivity is named Becquerel (Bq) in his honour.",
                "ஹென்றி பெக்கோரல் 1896-இல் இயற்கைக் கதிரியக்கத்தைக் கண்டறிந்தார்; கதிரியக்கத்தின் SI அலகு பெக்கோரல் (Bq) ஆகும்.",
            ),
            (
                "Which nuclear radiation has the highest penetrating power?",
                "கீழ்க்கண்ட அணுக்கரு கதிர்களில் அதிக ஊடுருவும் திறன் கொண்டது எது?",
                "Gamma ($\\gamma$) rays",
                "காமா ($\\gamma$) கதிர்கள்",
                [
                    ("Alpha ($\\alpha$) particles", "ஆல்பா ($\\alpha$) துகள்கள்"),
                    ("Beta ($\\beta$) particles", "பீட்டா ($\\beta$) துகள்கள்"),
                    ("Cathode rays", "கேத்தோடு கதிர்கள்"),
                ],
                "Gamma rays are high-energy electromagnetic waves with no mass or charge, giving them the highest penetrating power (while alpha has the highest ionizing power).",
                "காமா கதிர்கள் மின்சுமையும் நிறையும் அற்ற மின்காந்த அலைகள் என்பதால் அதிக ஊடுருவும் திறன் கொண்டவை; ஆல்பா துகள்கள் அதிக அயனியாக்கும் திறன் கொண்டவை.",
            ),
            (
                "An alpha ($\\alpha$) particle is identical to the nucleus of which atom?",
                "ஆல்பா ($\\alpha$) துகள் என்பது எந்த அணுவின் உட்கருவை ஒத்தது?",
                "Helium ($^4_2\\text{He}$)",
                "ஹீலியம் ($^4_2\\text{He}$)",
                [
                    ("Hydrogen ($^1_1\\text{H}$)", "ஹைட்ரஜன் ($^1_1\\text{H}$)"),
                    ("Lithium ($^7_3\\text{Li}$)", "லித்தியம் ($^7_3\\text{Li}$)"),
                    ("Carbon ($^{12}_6\\text{C}$)", "கார்பன் ($^{12}_6\\text{C}$)"),
                ],
                "An alpha particle consists of 2 protons and 2 neutrons, identical to a doubly ionized helium nucleus ($^4_2\\text{He}^{2+}$).",
                "ஆல்பா துகள் 2 புரோட்டான்கள் மற்றும் 2 நியூட்ரான்களைக் கொண்ட ஹீலியம் உட்கரு ($^4_2\\text{He}$) ஆகும்.",
            ),
            (
                "In a nuclear reactor, which substance is commonly used as a moderator to slow down fast neutrons?",
                "அணுக்கரு உலையில் வேகமாகச் செல்லும் நியூட்ரான்களை மெதுவாக்கும் தணிப்பானாகப் (Moderator) பயன்படுவது எது?",
                "Heavy water ($\\text{D}_2\\text{O}$) or Graphite",
                "கனநீர் ($\\text{D}_2\\text{O}$) அல்லது கிராஃபைட்",
                [
                    ("Cadmium rods", "காட்மியம் தண்டுகள்"),
                    ("Liquid sodium", "திரவ சோடியம்"),
                    ("Uranium-235", "யுரேனியம்-235"),
                ],
                "Heavy water ($\\text{D}_2\\text{O}$) and graphite act as moderators; cadmium/boron rods act as control rods that absorb excess neutrons.",
                "கனநீர் மற்றும் கிராஃபைட் தணிப்பான்களாகவும், காட்மியம்/போரான் தண்டுகள் கட்டுப்படுத்தும் தண்டுகளாகவும் பயன்படுகின்றன.",
            ),
            (
                "The tremendous energy of the Sun and stars is produced by:",
                "சூரியன் மற்றும் விண்மீன்களின் அபரிமிதமான ஆற்றல் எந்த வினையால் உருவாகிறது?",
                "Nuclear fusion of hydrogen into helium",
                "ஹைட்ரஜன் ஹீலியமாக மாறும் அணுக்கரு இணைவு (Nuclear fusion)",
                [
                    ("Nuclear fission of uranium", "யுரேனியத்தின் அணுக்கரு பிளவு"),
                    ("Chemical combustion of gases", "வாயுக்களின் வேதி எரிதல்"),
                    ("Radioactive beta decay", "கதிரியக்க பீட்டா சிதைவு"),
                ],
                "At extremely high core temperatures, light hydrogen nuclei fuse into helium nuclei releasing vast energy via $E = mc^2$.",
                "மிக அதிக வெப்பநிலையில் ஹைட்ரஜன் உட்கருக்கள் இணைந்து ஹீலியமாக மாறும் அணுக்கரு இணைவு வினையால் சூரிய ஆற்றல் உருவாகிறது.",
            ),
            (
                "Which radioactive isotope is used in the treatment of thyroid disorders (goitre/cancer)?",
                "தைராய்டு சுரப்பி நோய்களைக் குணப்படுத்தப் பயன்படும் கதிரியக்க ஐசோடோப்பு எது?",
                "Radio-iodine ($^{131}\\text{I}$)",
                "கதிரியக்க அயோடின் ($^{131}\\text{I}$)",
                [
                    ("Cobalt-60 ($^{60}\\text{Co}$)", "கோபால்ட்-60 ($^{60}\\text{Co}$)"),
                    ("Carbon-14 ($^{14}\\text{C}$)", "கார்பன்-14 ($^{14}\\text{C}$)"),
                    ("Sodium-24 ($^{24}\\text{Na}$)", "சோடியம்-24 ($^{24}\\text{Na}$)"),
                ],
                "Iodine-131 treats thyroid disorders; Cobalt-60 is used in cancer radiotherapy; Carbon-14 is used for radiocarbon dating.",
                "அயோடின்-131 தைராய்டு சிகிச்சைக்கும், கோபால்ட்-60 புற்றுநோய் சிகிச்சைக்கும், கார்பன்-14 தொல்பொருள் வயது கணிப்பிற்கும் பயன்படுகிறது.",
            ),
            (
                "What is the relation between mass defect ($m$) and energy ($E$) given by Albert Einstein?",
                "ஆல்பர்ட் ஐன்ஸ்டீன் வழங்கிய நிறை-ஆற்றல் சமன்பாடு எது?",
                "$E = mc^2$",
                "$E = mc^2$",
                [
                    ("$E = \\frac{1}{2}mv^2$", "$E = \\frac{1}{2}mv^2$"),
                    ("$E = h\\nu$", "$E = h\\nu$"),
                    ("$E = mgh$", "$E = mgh$"),
                ],
                "Einstein's mass-energy equivalence $E = mc^2$ explains the huge energy released during nuclear fission and fusion.",
                "ஐன்ஸ்டீனின் $E = mc^2$ சமன்பாடு அணுக்கரு வினைகளில் நிறை ஆற்றலாக மாறுவதை விளக்குகிறது.",
            ),
            (
                "During emission of one beta ($\\beta^-$) particle from a nucleus, the atomic number $Z$ and mass number $A$:",
                "ஒரு உட்கருவிலிருந்து பீட்டா ($\\beta^-$) துகள் வெளியேறும்போது அணு எண் $Z$ மற்றும் நிறை எண் $A$ எவ்வாறு மாறும்?",
                "$Z$ increases by 1 and $A$ remains unchanged",
                "$Z$ 1 அதிகரிக்கும்; $A$ மாறாது",
                [
                    ("$Z$ decreases by 2 and $A$ decreases by 4", "$Z$ 2 குறையும்; $A$ 4 குறையும்"),
                    ("$Z$ decreases by 1 and $A$ remains unchanged", "$Z$ 1 குறையும்; $A$ மாறாது"),
                    ("Both $Z$ and $A$ remain unchanged", "$Z$ மற்றும் $A$ இரண்டும் மாறாது"),
                ],
                "In $\\beta^-$ decay, a neutron converts into a proton and an electron, increasing $Z$ by 1 while $A$ stays constant.",
                "$\\beta^-$ சிதைவில் ஒரு நியூட்ரான் புரோட்டானாக மாறுவதால் அணு எண் $Z$ ஒன்று அதிகரிக்கும்; நிறை எண் $A$ மாறாது.",
            ),
        ],
    )

    return qs


def _physics_numericals() -> list[dict]:
    qs: list[dict] = []

    # 1. Newton's 2nd Law: F = m * a (6 Qs)
    for m, a in [(5, 4), (12, 3), (8, 5), (15, 2), (20, 4), (6, 7)]:
        f = m * a
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Laws of Motion",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 1: Laws of Motion",
                q_en=f"Calculate the net force required to accelerate a body of mass ${m}\\text{{ kg}}$ at ${a}\\text{{ m/s}}^2$.",
                q_ta=f"${m}\\text{{ கிகி}}$ நிறையுள்ள பொருளுக்கு ${a}\\text{{ மீ/வி}}^2$ முடுக்கத்தை ஏற்படுத்தத் தேவையான விசையைக் கணக்கிடுக.",
                correct_en=f"${f}\\text{{ N}}$",
                correct_ta=f"${f}\\text{{ நியூட்டன் (N)}}$",
                distractors=[
                    (f"${m + a}\\text{{ N}}$", f"${m + a}\\text{{ நியூட்டன் (N)}}$"),
                    (f"${f * 2}\\text{{ N}}$", f"${f * 2}\\text{{ நியூட்டன் (N)}}$"),
                    (f"${round(m / a, 2)}\\text{{ N}}$", f"${round(m / a, 2)}\\text{{ நியூட்டன் (N)}}$"),
                ],
                exp_en=f"By Newton's second law, $F = ma = {m} \\times {a} = {f}\\text{{ N}}$.",
                exp_ta=f"நியூட்டனின் இரண்டாம் விதிப்படி, $F = ma = {m} \\times {a} = {f}\\text{{ N}}$.",
            )
        )

    # 2. Weight on Earth: W = m * g (g = 9.8 m/s^2) (4 Qs)
    for m in [10, 25, 50, 60]:
        w = round(m * 9.8, 1)
        w_str = f"{int(w)}" if w == int(w) else f"{w}"
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Laws of Motion",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 1: Laws of Motion",
                q_en=f"What is the weight on Earth ($g = 9.8\\text{{ m/s}}^2$) of an object whose mass is ${m}\\text{{ kg}}$?",
                q_ta=f"${m}\\text{{ கிகி}}$ நிறையுள்ள பொருளின் பூமியில் எடை ($g = 9.8\\text{{ மீ/வி}}^2$) எவ்வளவு?",
                correct_en=f"${w_str}\\text{{ N}}$",
                correct_ta=f"${w_str}\\text{{ N}}$",
                distractors=[
                    (f"${m}\\text{{ N}}$", f"${m}\\text{{ N}}$"),
                    (f"${m * 10 + 20}\\text{{ N}}$", f"${m * 10 + 20}\\text{{ N}}$"),
                    (f"${round(m / 9.8, 2)}\\text{{ N}}$", f"${round(m / 9.8, 2)}\\text{{ N}}$"),
                ],
                exp_en=f"Weight $W = mg = {m} \\times 9.8 = {w_str}\\text{{ N}}$.",
                exp_ta=f"எடை $W = mg = {m} \\times 9.8 = {w_str}\\text{{ N}}$.",
            )
        )

    # 3. Linear Momentum: p = m * v (4 Qs)
    for m, v in [(4, 15), (10, 8), (25, 6), (12, 5)]:
        p = m * v
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Laws of Motion",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 1: Laws of Motion",
                q_en=f"Find the linear momentum of a body of mass ${m}\\text{{ kg}}$ moving with a velocity of ${v}\\text{{ m/s}}$.",
                q_ta=f"${m}\\text{{ கிகி}}$ நிறையுள்ள பொருள் ${v}\\text{{ மீ/வி}}$ திசைவேகத்தில் செல்லும்போது அதன் நேர்க்கோட்டு உந்தம் என்ன?",
                correct_en=f"${p}\\text{{ kg}}\\cdot\\text{{m/s}}$",
                correct_ta=f"${p}\\text{{ கிகி}}\\cdot\\text{{மீ/வி}}$",
                distractors=[
                    (f"${m + v}\\text{{ kg}}\\cdot\\text{{m/s}}$", f"${m + v}\\text{{ கிகி}}\\cdot\\text{{மீ/வி}}$"),
                    (f"${p // 2}\\text{{ kg}}\\cdot\\text{{m/s}}$", f"${p // 2}\\text{{ கிகி}}\\cdot\\text{{மீ/வி}}$"),
                    (f"${p * 2}\\text{{ kg}}\\cdot\\text{{m/s}}$", f"${p * 2}\\text{{ கிகி}}\\cdot\\text{{மீ/வி}}$"),
                ],
                exp_en=f"Linear momentum $p = mv = {m} \\times {v} = {p}\\text{{ kg}}\\cdot\\text{{m/s}}$.",
                exp_ta=f"நேர்க்கோட்டு உந்தம் $p = mv = {m} \\times {v} = {p}\\text{{ கிகி}}\\cdot\\text{{மீ/வி}}$.",
            )
        )

    # 4. Kinetic Energy: KE = 0.5 * m * v^2 (5 Qs)
    for m, v in [(2, 10), (4, 6), (6, 5), (10, 6), (8, 5)]:
        ke = (m * v * v) // 2
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Motion",
                anticipated_tag="Samacheer Kalvi Class 9 Science - Ch. 2: Motion",
                q_en=f"Calculate the kinetic energy of a body of mass ${m}\\text{{ kg}}$ moving at ${v}\\text{{ m/s}}$.",
                q_ta=f"${m}\\text{{ கிகி}}$ நிறையுள்ள பொருள் ${v}\\text{{ மீ/வி}}$ வேகத்தில் இயங்கும்போது அதன் இயக்க ஆற்றலைக் கணக்கிடுக.",
                correct_en=f"${ke}\\text{{ J}}$",
                correct_ta=f"${ke}\\text{{ ஜூல் (J)}}$",
                distractors=[
                    (f"${m * v}\\text{{ J}}$", f"${m * v}\\text{{ ஜூல் (J)}}$"),
                    (f"${m * v * v}\\text{{ J}}$", f"${m * v * v}\\text{{ ஜூல் (J)}}$"),
                    (f"${ke // 2}\\text{{ J}}$", f"${ke // 2}\\text{{ ஜூல் (J)}}$"),
                ],
                exp_en=f"$KE = \\frac{{1}}{{2}}mv^2 = \\frac{{1}}{{2}} \\times {m} \\times {v}^2 = {ke}\\text{{ J}}$.",
                exp_ta=f"இயக்க ஆற்றல் $KE = \\frac{{1}}{{2}}mv^2 = \\frac{{1}}{{2}} \\times {m} \\times {v}^2 = {ke}\\text{{ J}}$.",
            )
        )

    # 5. Potential Energy & Power (4 Qs)
    for m, h in [(5, 10), (12, 5), (8, 15)]:
        pe = m * 10 * h
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Motion",
                anticipated_tag="Samacheer Kalvi Class 9 Science - Ch. 2: Motion",
                q_en=f"Find the gravitational potential energy of a ${m}\\text{{ kg}}$ object raised to a height of ${h}\\text{{ m}}$ (take $g = 10\\text{{ m/s}}^2$).",
                q_ta=f"${m}\\text{{ கிகி}}$ நிறையுள்ள பொருளை ${h}\\text{{ மீ}}$ உயரத்திற்கு உயர்த்தும்போது அதன் நிலையாற்றல் என்ன? ($g = 10\\text{{ மீ/வி}}^2$)",
                correct_en=f"${pe}\\text{{ J}}$",
                correct_ta=f"${pe}\\text{{ ஜூல் (J)}}$",
                distractors=[
                    (f"${m * h}\\text{{ J}}$", f"${m * h}\\text{{ ஜூல் (J)}}$"),
                    (f"${pe // 2}\\text{{ J}}$", f"${pe // 2}\\text{{ ஜூல் (J)}}$"),
                    (f"${pe * 2}\\text{{ J}}$", f"${pe * 2}\\text{{ ஜூல் (J)}}$"),
                ],
                exp_en=f"$PE = mgh = {m} \\times 10 \\times {h} = {pe}\\text{{ J}}$.",
                exp_ta=f"நிலையாற்றல் $PE = mgh = {m} \\times 10 \\times {h} = {pe}\\text{{ J}}$.",
            )
        )

    # 6. Temperature Conversions: Celsius <-> Kelvin & Celsius <-> Fahrenheit (8 Qs)
    for c in [27, 37, 100, -23]:
        k = c + 273
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Thermal Physics",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 3: Thermal Physics",
                q_en=f"Convert ${c}^\\circ\\text{{C}}$ into the Kelvin scale (use $K = C + 273$).",
                q_ta=f"${c}^\\circ\\text{{C}}$ வெப்பநிலையை கெல்வின் (K) அளவுகோலுக்கு மாற்றுக ($K = C + 273$).",
                correct_en=f"${k}\\text{{ K}}$",
                correct_ta=f"${k}\\text{{ K}}$",
                distractors=[
                    (f"${abs(c - 273)}\\text{{ K}}$", f"${abs(c - 273)}\\text{{ K}}$"),
                    (f"${k + 100}\\text{{ K}}$", f"${k + 100}\\text{{ K}}$"),
                    (f"${k - 32}\\text{{ K}}$", f"${k - 32}\\text{{ K}}$"),
                ],
                exp_en=f"Using $K = C + 273$, we get $K = {c} + 273 = {k}\\text{{ K}}$.",
                exp_ta=f"$K = C + 273$ என்ற சூத்திரத்தின்படி, $K = {c} + 273 = {k}\\text{{ K}}$.",
            )
        )

    for c in [15, 25, 35, 50]:
        f_val = (9 * c) // 5 + 32
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Heat and Temperature",
                anticipated_tag="Samacheer Kalvi Class 7 Science - Ch. 1: Heat and Temperature",
                q_en=f"Convert ${c}^\\circ\\text{{C}}$ into degrees Fahrenheit ($^\\circ\\text{{F}}$).",
                q_ta=f"${c}^\\circ\\text{{C}}$ வெப்பநிலையை ஃபாரன்ஹீட் ($^\\circ\\text{{F}}$) அளவுகோலுக்கு மாற்றுக.",
                correct_en=f"${f_val}^\\circ\\text{{F}}$",
                correct_ta=f"${f_val}^\\circ\\text{{F}}$",
                distractors=[
                    (f"${c + 32}^\\circ\\text{{F}}$", f"${c + 32}^\\circ\\text{{F}}$"),
                    (f"${f_val + 18}^\\circ\\text{{F}}$", f"${f_val + 18}^\\circ\\text{{F}}$"),
                    (f"${f_val - 10}^\\circ\\text{{F}}$", f"${f_val - 10}^\\circ\\text{{F}}$"),
                ],
                exp_en=f"$F = \\frac{{9}}{{5}}C + 32 = \\frac{{9}}{{5}}({c}) + 32 = {f_val}^\\circ\\text{{F}}$.",
                exp_ta=f"ஃபாரன்ஹீட் வெப்பநிலை $F = \\frac{{9}}{{5}}C + 32 = \\frac{{9}}{{5}}({c}) + 32 = {f_val}^\\circ\\text{{F}}$.",
            )
        )

    # 7. Optics: Lens Power P = 1 / f (6 Qs)
    for f_cm, lens_en, lens_ta in [
        (25, "convex", "குவி"),
        (50, "convex", "குவி"),
        (20, "convex", "குவி"),
        (-25, "concave", "குழி"),
        (-50, "concave", "குழி"),
        (-40, "concave", "குழி"),
    ]:
        p = 100 / f_cm
        p_str = f"{p:+.1f}" if p != int(p) else f"{int(p):+d}"
        wrong_sign = f"{-p:+.1f}" if p != int(p) else f"{-int(p):+d}"
        half_p = f"{p / 2:+.2f}"
        dbl_p = f"{p * 2:+.1f}" if (p * 2) != int(p * 2) else f"{int(p * 2):+d}"
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Optics",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 2: Optics",
                q_en=f"What is the power of a {lens_en} lens of focal length ${abs(f_cm)}\\text{{ cm}}$?",
                q_ta=f"${abs(f_cm)}\\text{{ செ.மீ}}$ குவியத்தொலைவு கொண்ட {lens_ta} லென்சின் திறன் என்ன?",
                correct_en=f"${p_str}\\text{{ D}}$",
                correct_ta=f"${p_str}\\text{{ D}}$",
                distractors=[
                    (f"${wrong_sign}\\text{{ D}}$", f"${wrong_sign}\\text{{ D}}$"),
                    (f"${half_p}\\text{{ D}}$", f"${half_p}\\text{{ D}}$"),
                    (f"${dbl_p}\\text{{ D}}$", f"${dbl_p}\\text{{ D}}$"),
                ],
                exp_en=f"Focal length $f = {f_cm / 100}\\text{{ m}}$. Power $P = \\frac{{1}}{{f}} = \\frac{{1}}{{{f_cm / 100}}} = {p_str}\\text{{ D}}$.",
                exp_ta=f"குவியத்தொலைவு $f = {f_cm / 100}\\text{{ மீ}}$. திறன் $P = \\frac{{1}}{{f}} = {p_str}\\text{{ D}}$.",
            )
        )

    # 8. Electricity: Ohm's Law (V = IR), Series & Parallel Resistance, Power & Joule Heating (14 Qs)
    for v, r in [(12, 4), (24, 6), (220, 44), (15, 5)]:
        i = v // r
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Electricity",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 4: Electricity",
                q_en=f"A potential difference of ${v}\\text{{ V}}$ is applied across a resistor of ${r}\\,\\Omega$. Find the current flowing through it.",
                q_ta=f"${r}\\,\\Omega$ மின்தடையாக்கியின் முனைகளுக்கு இடையே ${v}\\text{{ V}}$ மின்னழுத்த வேறுபாடு கொடுக்கப்பட்டால் பாயும் மின்னோட்டம் எவ்வளவு?",
                correct_en=f"${i}\\text{{ A}}$",
                correct_ta=f"${i}\\text{{ A}}$",
                distractors=[
                    (f"${v * r}\\text{{ A}}$", f"${v * r}\\text{{ A}}$"),
                    (f"${i * 2}\\text{{ A}}$", f"${i * 2}\\text{{ A}}$"),
                    (f"${round(r / v, 2)}\\text{{ A}}$", f"${round(r / v, 2)}\\text{{ A}}$"),
                ],
                exp_en=f"By Ohm's law, $I = \\frac{{V}}{{R}} = \\frac{{{v}}}{{{r}}} = {i}\\text{{ A}}$.",
                exp_ta=f"ஓம் விதிப்படி, $I = \\frac{{V}}{{R}} = \\frac{{{v}}}{{{r}}} = {i}\\text{{ A}}$.",
            )
        )

    for r1, r2, r3 in [(2, 3, 5), (4, 6, 10), (5, 10, 15)]:
        rs = r1 + r2 + r3
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Electricity",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 4: Electricity",
                q_en=f"Three resistors of ${r1}\\,\\Omega$, ${r2}\\,\\Omega$, and ${r3}\\,\\Omega$ are connected in series. What is their effective resistance?",
                q_ta=f"${r1}\\,\\Omega$, ${r2}\\,\\Omega$ மற்றும் ${r3}\\,\\Omega$ மின்தடையாக்கிகள் தொடர் இணைப்பில் இணைக்கப்படும்போது தொகுபயன் மின்தடை என்ன?",
                correct_en=f"${rs}\\,\\Omega$",
                correct_ta=f"${rs}\\,\\Omega$",
                distractors=[
                    (f"${rs + r1}\\,\\Omega$", f"${rs + r1}\\,\\Omega$"),
                    (f"${rs // 2}\\,\\Omega$", f"${rs // 2}\\,\\Omega$"),
                    (f"${r1 * r2 + 1}\\,\\Omega$", f"${r1 * r2 + 1}\\,\\Omega$"),
                ],
                exp_en=f"In series, $R_s = R_1 + R_2 + R_3 = {r1} + {r2} + {r3} = {rs}\\,\\Omega$.",
                exp_ta=f"தொடர் இணைப்பில் $R_s = R_1 + R_2 + R_3 = {r1} + {r2} + {r3} = {rs}\\,\\Omega$.",
            )
        )

    for r1, r2 in [(6, 3), (12, 4), (10, 10), (6, 6)]:
        rp = (r1 * r2) // (r1 + r2)
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Electricity",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 4: Electricity",
                q_en=f"Two resistors of ${r1}\\,\\Omega$ and ${r2}\\,\\Omega$ are connected in parallel. Find their equivalent resistance.",
                q_ta=f"${r1}\\,\\Omega$ மற்றும் ${r2}\\,\\Omega$ ஆகிய இரு மின்தடையாக்கிகள் பக்க இணைப்பில் இணைக்கப்பட்டால் தொகுபயன் மின்தடை என்ன?",
                correct_en=f"${rp}\\,\\Omega$",
                correct_ta=f"${rp}\\,\\Omega$",
                distractors=[
                    (f"${r1 + r2}\\,\\Omega$", f"${r1 + r2}\\,\\Omega$"),
                    (f"${rp * 2}\\,\\Omega$", f"${rp * 2}\\,\\Omega$"),
                    (f"${r1 * r2}\\,\\Omega$", f"${r1 * r2}\\,\\Omega$"),
                ],
                exp_en=f"In parallel, $R_p = \\frac{{R_1 R_2}}{{R_1 + R_2}} = \\frac{{{r1} \\times {r2}}}{{{r1} + {r2}}} = {rp}\\,\\Omega$.",
                exp_ta=f"பக்க இணைப்பில் $R_p = \\frac{{R_1 R_2}}{{R_1 + R_2}} = \\frac{{{r1} \\times {r2}}}{{{r1} + {r2}}} = {rp}\\,\\Omega$.",
            )
        )

    for i, r, t in [(2, 5, 10), (3, 4, 5), (5, 2, 20)]:
        h = i * i * r * t
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Electricity",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 4: Electricity",
                q_en=f"A current of ${i}\\text{{ A}}$ flows through a ${r}\\,\\Omega$ resistor for ${t}\\text{{ s}}$. Calculate the heat produced using Joule's law.",
                q_ta=f"${r}\\,\\Omega$ மின்தடையாக்கி வழியே ${i}\\text{{ A}}$ மின்னோட்டம் ${t}\\text{{ வினாடிகளுக்கு}}$ பாயும்போது உருவாகும் வெப்ப ஆற்றலைக் கணக்கிடுக.",
                correct_en=f"${h}\\text{{ J}}$",
                correct_ta=f"${h}\\text{{ ஜூல் (J)}}$",
                distractors=[
                    (f"${i * r * t}\\text{{ J}}$", f"${i * r * t}\\text{{ ஜூல் (J)}}$"),
                    (f"${h * 2}\\text{{ J}}$", f"${h * 2}\\text{{ ஜூல் (J)}}$"),
                    (f"${h + 50}\\text{{ J}}$", f"${h + 50}\\text{{ ஜூல் (J)}}$"),
                ],
                exp_en=f"By Joule's law of heating, $H = I^2 R t = {i}^2 \\times {r} \\times {t} = {h}\\text{{ J}}$.",
                exp_ta=f"ஜூல் வெப்ப விதிப்படி, $H = I^2 R t = {i}^2 \\times {r} \\times {t} = {h}\\text{{ J}}$.",
            )
        )

    # 9. Acoustics: Wave Velocity v = n * lambda & Echo Distance (5 Qs)
    for n, lam in [(200, 1.7), (500, 0.68), (100, 3.4)]:
        v = round(n * lam)
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Acoustics",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 5: Acoustics",
                q_en=f"A sound wave has a frequency of ${n}\\text{{ Hz}}$ and a wavelength of ${lam}\\text{{ m}}$. What is its velocity?",
                q_ta=f"${n}\\text{{ Hz}}$ அதிர்வெண்ணும் ${lam}\\text{{ மீ}}$ அலைநீளமும் கொண்ட ஒலி அலையின் திசைவேகம் என்ன?",
                correct_en=f"${v}\\text{{ m/s}}$",
                correct_ta=f"${v}\\text{{ மீ/வி}}$",
                distractors=[
                    (f"${v // 2}\\text{{ m/s}}$", f"${v // 2}\\text{{ மீ/வி}}$"),
                    (f"${v * 2}\\text{{ m/s}}$", f"${v * 2}\\text{{ மீ/வி}}$"),
                    (f"${round(n / lam)}\\text{{ m/s}}$", f"${round(n / lam)}\\text{{ மீ/வி}}$"),
                ],
                exp_en=f"Wave velocity $v = n\\lambda = {n} \\times {lam} = {v}\\text{{ m/s}}$.",
                exp_ta=f"அலைத் திசைவேகம் $v = n\\lambda = {n} \\times {lam} = {v}\\text{{ மீ/வி}}$.",
            )
        )

    for t in [2, 4]:
        d = (340 * t) // 2
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Acoustics",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 5: Acoustics",
                q_en=f"A person claps near a cliff and hears the echo after ${t}\\text{{ s}}$. If the speed of sound is $340\\text{{ m/s}}$, find the distance of the cliff.",
                q_ta=f"ஒருவர் குன்றின் அருகே கைதட்டிய ${t}\\text{{ வினாடிகளுக்குப்}}$ பிறகு எதிரொலியைக் கேட்கிறார். ஒலியின் வேகம் $340\\text{{ மீ/வி}}$ எனில் குன்றின் தொலைவு என்ன?",
                correct_en=f"${d}\\text{{ m}}$",
                correct_ta=f"${d}\\text{{ மீ}}$",
                distractors=[
                    (f"${340 * t}\\text{{ m}}$", f"${340 * t}\\text{{ மீ}}$"),
                    (f"${d // 2}\\text{{ m}}$", f"${d // 2}\\text{{ மீ}}$"),
                    (f"${d + 170}\\text{{ m}}$", f"${d + 170}\\text{{ மீ}}$"),
                ],
                exp_en=f"Distance to reflecting surface $d = \\frac{{vt}}{{2}} = \\frac{{340 \\times {t}}}{{2}} = {d}\\text{{ m}}$.",
                exp_ta=f"எதிரொலிக்கும் பரப்பின் தொலைவு $d = \\frac{{vt}}{{2}} = \\frac{{340 \\times {t}}}{{2}} = {d}\\text{{ மீ}}$.",
            )
        )

    # 10. Nuclear Physics: Half-life & Alpha Decay (4 Qs)
    for n0, half_lives in [(80, 3), (100, 2)]:
        rem = n0 // (2 ** half_lives)
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Nuclear Physics",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 6: Nuclear Physics",
                q_en=f"A radioactive sample initially has mass ${n0}\\text{{ g}}$. How much remains undecayed after ${half_lives}$ half-lives?",
                q_ta=f"ஆரம்பத்தில் ${n0}\\text{{ கி}}$ நிறையுள்ள கதிரியக்கப் பொருள் ${half_lives}$ அரை ஆயுட்காலங்களுக்குப் பிறகு எவ்வளவு எஞ்சியிருக்கும்?",
                correct_en=f"${rem}\\text{{ g}}$",
                correct_ta=f"${rem}\\text{{ கி}}$",
                distractors=[
                    (f"${n0 - rem}\\text{{ g}}$", f"${n0 - rem}\\text{{ கி}}$"),
                    (f"${rem * 2}\\text{{ g}}$", f"${rem * 2}\\text{{ கி}}$"),
                    (f"${rem // 2}\\text{{ g}}$", f"${rem // 2}\\text{{ கி}}$"),
                ],
                exp_en=f"Remaining mass $N = \\frac{{N_0}}{{2^n}} = \\frac{{{n0}}}{{2^{{{half_lives}}}}} = {rem}\\text{{ g}}$.",
                exp_ta=f"எஞ்சிய நிறை $N = \\frac{{N_0}}{{2^n}} = \\frac{{{n0}}}{{2^{{{half_lives}}}}} = {rem}\\text{{ கி}}$.",
            )
        )

    for elem, z, a in [("Uranium", 92, 238), ("Radium", 88, 226)]:
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Nuclear Physics",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 6: Nuclear Physics",
                q_en=f"When $^{{{a}}}_{{{z}}}\\text{{{elem}}}$ undergoes one alpha ($\\alpha$) decay, what are the atomic number $Z$ and mass number $A$ of the daughter nucleus?",
                q_ta=f"$^{{{a}}}_{{{z}}}\\text{{{elem}}}$ ஒரு ஆல்பா ($\\alpha$) சிதைவிற்கு உட்படும்போது உருவாகும் சேய் உட்கருவின் அணு எண் ($Z$) மற்றும் நிறை எண் ($A$) யாவை?",
                correct_en=f"$Z = {z - 2},\\; A = {a - 4}$",
                correct_ta=f"$Z = {z - 2},\\; A = {a - 4}$",
                distractors=[
                    (f"$Z = {z + 1},\\; A = {a}$", f"$Z = {z + 1},\\; A = {a}$"),
                    (f"$Z = {z - 4},\\; A = {a - 2}$", f"$Z = {z - 4},\\; A = {a - 2}$"),
                    (f"$Z = {z - 1},\\; A = {a - 4}$", f"$Z = {z - 1},\\; A = {a - 4}$"),
                ],
                exp_en=f"Alpha emission removes $^4_2\\text{{He}}$, so $Z' = {z} - 2 = {z - 2}$ and $A' = {a} - 4 = {a - 4}$.",
                exp_ta=f"ஆல்பா சிதைவில் $^4_2\\text{{He}}$ வெளியேறுவதால் $Z' = {z} - 2 = {z - 2}$ மற்றும் $A' = {a} - 4 = {a - 4}$.",
            )
        )

    return qs


def _chemistry_conceptual() -> list[dict]:
    qs: list[dict] = []

    # --- 1. Atomic Structure ---
    _add_batch(
        qs,
        "Atomic Structure",
        "Samacheer Kalvi Class 9 Science - Ch. 11: Atomic Structure",
        [
            (
                "Who discovered the neutron in 1932?",
                "1932-ஆம் ஆண்டு நியூட்ரானைக் கண்டறிந்தவர் யார்?",
                "James Chadwick",
                "ஜேம்ஸ் சாட்விக்",
                [
                    ("J. J. Thomson", "ஜே. ஜே. தாம்சன்"),
                    ("Ernest Rutherford", "எர்னஸ்ட் ரூதர்ஃபோர்டு"),
                    ("Niels Bohr", "நீல்ஸ் போர்"),
                ],
                "James Chadwick discovered the uncharged neutron in 1932 by bombarding beryllium with alpha particles.",
                "ஜேம்ஸ் சாட்விக் 1932-இல் மின்சுமையற்ற நியூட்ரானைக் கண்டறிந்தார்.",
            ),
            (
                "Atoms of the same element having the same atomic number ($Z$) but different mass numbers ($A$) are called:",
                "ஒரே அணு எண்ணும் ($Z$) வெவ்வேறு நிறை எண்ணும் ($A$) கொண்ட ஒரே தனிமத்தின் அணுக்கள் எவ்வாறு அழைக்கப்படுகின்றன?",
                "Isotopes",
                "ஐசோடோப்புகள் (Isotopes)",
                [
                    ("Isobars", "ஐசோபார்கள்"),
                    ("Isotones", "ஐசோடோன்கள்"),
                    ("Isomers", "மாற்றியங்கள்"),
                ],
                "Isotopes have the same number of protons ($Z$) but different numbers of neutrons, e.g., $^{35}_{17}\\text{Cl}$ and $^{37}_{17}\\text{Cl}$.",
                "ஒரே புரோட்டான் எண்ணும் வெவ்வேறு நியூட்ரான் எண்ணும் கொண்டவை ஐசோடோப்புகள் (எ.கா., $^{35}_{17}\\text{Cl}$, $^{37}_{17}\\text{Cl}$).",
            ),
            (
                "Atoms of different elements having the same mass number ($A$) but different atomic numbers ($Z$), such as $^{40}_{18}\\text{Ar}$ and $^{40}_{20}\\text{Ca}$, are called:",
                "$^{40}_{18}\\text{Ar}$ மற்றும் $^{40}_{20}\\text{Ca}$ போன்று ஒரே நிறை எண்ணும் ($A$) வெவ்வேறு அணு எண்ணும் ($Z$) கொண்ட அணுக்கள்:",
                "Isobars",
                "ஐசோபார்கள் (Isobars)",
                [
                    ("Isotopes", "ஐசோடோப்புகள்"),
                    ("Isotones", "ஐசோடோன்கள்"),
                    ("Allotropes", "புறவேற்றுமை வடிவங்கள்"),
                ],
                "Isobars have the same mass number $A$ (total nucleons) but different atomic numbers $Z$.",
                "ஒரே நிறை எண்ணையும் வெவ்வேறு அணு எண்களையும் கொண்ட வெவ்வேறு தனிம அணுக்கள் ஐசோபார்கள் எனப்படும்.",
            ),
            (
                "Atoms of different elements having the same number of neutrons, such as $^{13}_6\\text{C}$ and $^{14}_7\\text{N}$, are called:",
                "$^{13}_6\\text{C}$ மற்றும் $^{14}_7\\text{N}$ போன்று சம எண்ணிக்கையிலான நியூட்ரான்களைக் கொண்ட வெவ்வேறு தனிம அணுக்கள்:",
                "Isotones",
                "ஐசோடோன்கள் (Isotones)",
                [
                    ("Isotopes", "ஐசோடோப்புகள்"),
                    ("Isobars", "ஐசோபார்கள்"),
                    ("Isoelectronic species", "சம எலக்ட்ரான் இனங்கள்"),
                ],
                "Both $^{13}_6\\text{C}$ ($13-6=7$) and $^{14}_7\\text{N}$ ($14-7=7$) have 7 neutrons, making them isotones.",
                "$^{13}_6\\text{C}$ ($13-6=7$) மற்றும் $^{14}_7\\text{N}$ ($14-7=7$) ஆகிய இரண்டும் 7 நியூட்ரான்களைக் கொண்டுள்ளதால் இவை ஐசோடோன்கள் ஆகும்.",
            ),
            (
                "What is the maximum number of electrons that can be accommodated in the $M$-shell ($n = 3$)?",
                "$M$-கூட்டில் ($n = 3$) இடம்பெறக்கூடிய அதிகபட்ச எலக்ட்ரான்களின் எண்ணிக்கை என்ன?",
                "$18$",
                "$18$",
                [
                    ("$2$", "$2$"),
                    ("$8$", "$8$"),
                    ("$32$", "$32$"),
                ],
                "By the Bohr-Bury rule, maximum electrons in shell $n$ is $2n^2$. For $M$-shell ($n=3$), $2(3)^2 = 18$.",
                "போர்-பரி விதிப்படி $n$-ஆவது கூட்டில் அதிகபட்ச எலக்ட்ரான்கள் $2n^2$. $M$-கூட்டிற்கு ($n=3$), $2(3)^2 = 18$.",
            ),
            (
                "Which quantum number determines the shape of an atomic orbital?",
                "அணு ஆர்பிட்டாலின் வடிவத்தைத் தீர்மானிக்கும் குவாண்டம் எண் எது?",
                "Azimuthal (subsidiary) quantum number ($l$)",
                "கோண உந்த (துணை) குவாண்டம் எண் ($l$)",
                [
                    ("Principal quantum number ($n$)", "முதன்மை குவாண்டம் எண் ($n$)"),
                    ("Magnetic quantum number ($m$)", "காந்த குவாண்டம் எண் ($m$)"),
                    ("Spin quantum number ($s$)", "தற்சுழற்சி குவாண்டம் எண் ($s$)"),
                ],
                "The azimuthal quantum number $l$ defines subshells ($s, p, d, f$) and orbital shapes; $n$ defines size/energy, $m$ defines orientation.",
                "துணை குவாண்டம் எண் ($l$) ஆர்பிட்டாலின் வடிவத்தையும் ($s, p, d, f$), $n$ ஆற்றல் மட்டத்தையும், $m$ திசையமைப்பையும் குறிக்கும்.",
            ),
            (
                "Rutherford's alpha-particle scattering experiment led to the discovery of the:",
                "ரூதர்ஃபோர்டின் ஆல்பா துகள் சிதறல் சோதனை எதனைக் கண்டறிய வழிவகுத்தது?",
                "Atomic nucleus",
                "அணுக்கரு (Atomic nucleus)",
                [
                    ("Electron", "எலக்ட்ரான்"),
                    ("Neutron", "நியூட்ரான்"),
                    ("Valence shell", "இணைதிறன் கூடு"),
                ],
                "Most alpha particles passed undeflected while a few bounced back, proving that positive charge and mass are concentrated in a tiny central nucleus.",
                "சில ஆல்பா துகள்கள் மட்டும் எதிர்த்திசையில் திரும்பியதால் அணுவின் மையத்தில் சிறிய நேர்மின் அணுக்கரு இருப்பது நிரூபிக்கப்பட்டது.",
            ),
            (
                "What is the electronic configuration of Chlorine ($Z = 17$)?",
                "குளோரின் ($Z = 17$)-இன் எலக்ட்ரான் அமைப்பு என்ன?",
                "$2, 8, 7$",
                "$2, 8, 7$",
                [
                    ("$2, 8, 8$", "$2, 8, 8$"),
                    ("$2, 7, 8$", "$2, 7, 8$"),
                    ("$2, 8, 6, 1$", "$2, 8, 6, 1$"),
                ],
                "Chlorine ($Z=17$) fills $K=2$, $L=8$, and $M=7$, giving a valency of 1.",
                "குளோரின் ($Z=17$) அணுவின் கூடுகளில் எலக்ட்ரான்கள் $K=2, L=8, M=7$ என நிரம்பும்.",
            ),
            (
                "What is the value of Avogadro's number ($N_A$)?",
                "அவகாட்ரோ எண்ணின் ($N_A$) மதிப்பு என்ன?",
                "$6.023 \\times 10^{23}\\text{ mol}^{-1}$",
                "$6.023 \\times 10^{23}\\text{ மோல்}^{-1}$",
                [
                    ("$6.626 \\times 10^{-34}\\text{ mol}^{-1}$", "$6.626 \\times 10^{-34}\\text{ மோல்}^{-1}$"),
                    ("$1.602 \\times 10^{-19}\\text{ mol}^{-1}$", "$1.602 \\times 10^{-19}\\text{ மோல்}^{-1}$"),
                    ("$3.0 \\times 10^{8}\\text{ mol}^{-1}$", "$3.0 \\times 10^{8}\\text{ மோல்}^{-1}$"),
                ],
                "One mole of any substance contains $6.023 \\times 10^{23}$ particles (atoms, molecules, or ions).",
                "ஒரு மோல் பொருளில் $6.023 \\times 10^{23}$ துகள்கள் இருக்கும்; இது அவகாட்ரோ எண் எனப்படும்.",
            ),
            (
                "What is the molar volume of any ideal gas at STP ($273\\text{ K}$ and $1\\text{ atm}$)?",
                "திட்ட வெப்ப அழுத்த நிலையில் (STP) எந்த ஒரு வாயுவின் 1 மோலின் கன அளவு (மோலார் கன அளவு) என்ன?",
                "$22.4\\text{ litres}$",
                "$22.4\\text{ லிட்டர்}$",
                [
                    ("$11.2\\text{ litres}$", "$11.2\\text{ லிட்டர்}$"),
                    ("$44.8\\text{ litres}$", "$44.8\\text{ லிட்டர்}$"),
                    ("$1.0\\text{ litre}$", "$1.0\\text{ லிட்டர்}$"),
                ],
                "By Avogadro's hypothesis, 1 mole of any gas occupies $22.4\\text{ L}$ ($22,400\\text{ mL}$) at STP.",
                "அவகாட்ரோ கருதுகோளின்படி STP நிலையில் 1 மோல் வாயுவின் கன அளவு $22.4\\text{ லிட்டர்}$ ஆகும்.",
            ),
        ],
    )

    # --- 2. Periodic Classification of Elements ---
    _add_batch(
        qs,
        "Periodic Classification of Elements",
        "Samacheer Kalvi Class 10 Science - Ch. 8: Periodic Classification of Elements",
        [
            (
                "The Modern Periodic Law, proposed by Henry Moseley, states that properties of elements are periodic functions of their:",
                "ஹென்றி மோஸ்லே முன்மொழிந்த நவீன ஆவர்த்தன விதியின்படி, தனிமங்களின் பண்புகள் எவற்றின் ஆவர்த்தன சார்பு ஆகும்?",
                "Atomic numbers",
                "அணு எண்கள் (Atomic numbers)",
                [
                    ("Atomic masses", "அணு நிறைகள்"),
                    ("Mass numbers", "நிறை எண்கள்"),
                    ("Number of neutrons", "நியூட்ரான்களின் எண்ணிக்கை"),
                ],
                "Mendeleev used atomic mass, whereas Moseley established that atomic number ($Z$) is the fundamental periodic property.",
                "மெண்டலீப் அணு நிறையைப் பயன்படுத்தினார்; ஆனால் மோஸ்லே அணு எண்ணே ($Z$) அடிப்படை ஆவர்த்தன பண்பு என நிறுவினார்.",
            ),
            (
                "How many periods (horizontal rows) and groups (vertical columns) are present in the Modern Periodic Table?",
                "நவீன தனிம வரிசை அட்டவணையில் எத்தனை தொடர்கள் (Periods) மற்றும் தொகுதிகள் (Groups) உள்ளன?",
                "$7$ periods and $18$ groups",
                "$7$ தொடர்கள் மற்றும் $18$ தொகுதிகள்",
                [
                    ("$18$ periods and $7$ groups", "$18$ தொடர்கள் மற்றும் $7$ தொகுதிகள்"),
                    ("$8$ periods and $16$ groups", "$8$ தொடர்கள் மற்றும் $16$ தொகுதிகள்"),
                    ("$7$ periods and $8$ groups", "$7$ தொடர்கள் மற்றும் $8$ தொகுதிகள்"),
                ],
                "The Modern Periodic Table contains 7 horizontal periods and 18 vertical groups.",
                "நவீன தனிம வரிசை அட்டவணையில் 7 கிடைமட்டத் தொடர்களும் 18 செங்குத்துத் தொகுதிகளும் உள்ளன.",
            ),
            (
                "Elements of Group 17 ($\\text{F}, \\text{Cl}, \\text{Br}, \\text{I}$) are collectively known as:",
                "17-ஆம் தொகுதித் தனிமங்கள் ($\\text{F}, \\text{Cl}, \\text{Br}, \\text{I}$) எவ்வாறு அழைக்கப்படுகின்றன?",
                "Halogens (salt-formers)",
                "ஹாலஜன்கள் (உப்பீனிகள்)",
                [
                    ("Alkali metals", "கார உலோகங்கள்"),
                    ("Noble gases", "மந்த வாயுக்கள்"),
                    ("Chalcogens", "சால்கோஜன்கள்"),
                ],
                "Group 17 elements have 7 valence electrons and form salts with metals, hence called halogens.",
                "17-ஆம் தொகுதித் தனிமங்கள் உலோகங்களுடன் வினைபுரிந்து உப்புகளை உருவாக்குவதால் உப்பீனிகள் (ஹாலஜன்கள்) எனப்படுகின்றன.",
            ),
            (
                "Which element has the highest electronegativity in the periodic table?",
                "தனிம வரிசை அட்டவணையில் மிக அதிக எலக்ட்ரான் கவர்தன்மை (Electronegativity) கொண்ட தனிமம் எது?",
                "Fluorine ($\\text{F}$)",
                "ஃபுளூரின் ($\\text{F}$)",
                [
                    ("Chlorine ($\\text{Cl}$)", "குளோரின் ($\\text{Cl}$)"),
                    ("Oxygen ($\\text{O}$)", "ஆக்ஸிஜன் ($\\text{O}$)"),
                    ("Cesium ($\\text{Cs}$)", "சீசியம் ($\\text{Cs}$)"),
                ],
                "Fluorine has the highest Pauling electronegativity ($4.0$) due to its tiny atomic radius and high effective nuclear charge.",
                "ஃபுளூரின் சிறிய அணு ஆரமும் அதிக அணுக்கரு மின்சுமையும் கொண்டதால் அதிகபட்ச எலக்ட்ரான் கவர்தன்மை ($4.0$) பெற்றுள்ளது.",
            ),
            (
                "As we move from left to right across a period in the periodic table, atomic radius generally:",
                "தனிம வரிசை அட்டவணையில் ஒரு தொடரில் இடமிருந்து வலமாகச் செல்லும்போது அணு ஆரம் பொதுவாக:",
                "Decreases",
                "குறையும்",
                [
                    ("Increases", "அதிகரிக்கும்"),
                    ("Remains constant", "மாறாமல் இருக்கும்"),
                    ("First increases then becomes zero", "முதலில் அதிகரித்துப் பின் சுழியாகும்"),
                ],
                "Across a period, electrons enter the same shell while nuclear charge increases, pulling the outer shell closer and reducing atomic radius.",
                "தொடரில் இடமிருந்து வலமாக அணுக்கரு மின்சுமை அதிகரிப்பதால் எலக்ட்ரான்கள் உள்ளே ஈர்க்கப்பட்டு அணு ஆரம் குறையும்.",
            ),
            (
                "Group 18 elements (He, Ne, Ar, Kr, Xe, Rn) are chemically inert because they have:",
                "18-ஆம் தொகுதித் தனிமங்கள் (மந்த வாயுக்கள்) வேதிவினைகளில் ஈடுபடாமல் இருக்கக் காரணம்:",
                "Completely filled valence electron shells (stable octet/duplet)",
                "முழுமையாக நிரம்பிய இணைதிறன் எலக்ட்ரான் கூடுகள் (நிலைத்த எண்ம/இரும அமைப்பு)",
                [
                    ("Very low ionization energy", "மிகக் குறைந்த அயனியாக்கும் ஆற்றல்"),
                    ("Zero atomic mass", "சுழி அணு நிறை"),
                    ("Unpaired d-electrons", "இணையாத d-எலக்ட்ரான்கள்"),
                ],
                "Noble gases have stable $ns^2np^6$ (or $1s^2$ for He) configurations with zero valency.",
                "மந்த வாயுக்கள் நிலைத்த $ns^2np^6$ (ஹீலியத்திற்கு $1s^2$) அமைப்பைக் கொண்டிருப்பதால் அவற்றின் இணைதிறன் சுழியாகும்.",
            ),
            (
                "Which group contains the alkali metals ($\\text{Li}, \\text{Na}, \\text{K}$)?",
                "கார உலோகங்கள் ($\\text{Li}, \\text{Na}, \\text{K}$) எந்தத் தொகுதியில் இடம்பெற்றுள்ளன?",
                "Group 1",
                "தொகுதி 1",
                [
                    ("Group 2", "தொகுதி 2"),
                    ("Group 16", "தொகுதி 16"),
                    ("Group 17", "தொகுதி 17"),
                ],
                "Group 1 elements (excluding hydrogen) are soft, highly reactive alkali metals with 1 valence electron.",
                "தொகுதி 1-இல் உள்ள தனிமங்கள் (ஹைட்ரஜன் தவிர) 1 இணைதிறன் எலக்ட்ரான் கொண்ட கார உலோகங்கள் ஆகும்.",
            ),
            (
                "Which non-metal is a liquid at room temperature?",
                "அறை வெப்பநிலையில் திரவ நிலையில் உள்ள அலோகம் (Non-metal) எது?",
                "Bromine ($\\text{Br}_2$)",
                "புரோமின் ($\\text{Br}_2$)",
                [
                    ("Mercury ($\\text{Hg}$)", "பாதரசம் ($\\text{Hg}$)"),
                    ("Chlorine ($\\text{Cl}_2$)", "குளோரின் ($\\text{Cl}_2$)"),
                    ("Iodine ($\\text{I}_2$)", "அயோடின் ($\\text{I}_2$)"),
                ],
                "Bromine is the only non-metal that is liquid at room temperature, while mercury is the only liquid metal at room temperature.",
                "புரோமின் அறை வெப்பநிலையில் திரவமாக உள்ள ஒரே அலோகம்; பாதரசம் திரவமாக உள்ள உலோகம் ஆகும்.",
            ),
        ],
    )

    # --- 3. Chemical Bonding ---
    _add_batch(
        qs,
        "Chemical Bonding",
        "Samacheer Kalvi Class 9 Science - Ch. 13: Chemical Bonding",
        [
            (
                "Which type of chemical bond is formed by the complete transfer of electrons from a metal to a non-metal (e.g., $\\text{NaCl}$)?",
                "உலோகத்திலிருந்து அலோகத்திற்கு எலக்ட்ரான்கள் முழுமையாகப் பரிமாற்றம் செய்யப்படுவதால் (எ.கா., $\\text{NaCl}$) உருவாகும் பிணைப்பு எது?",
                "Ionic (Electrovalent) bond",
                "அயனிப் பிணைப்பு (நிலைமின் பிணைப்பு)",
                [
                    ("Covalent bond", "சகப்பிணைப்பு"),
                    ("Coordinate bond", "ஈதல் சகப்பிணைப்பு"),
                    ("Hydrogen bond", "ஹைட்ரஜன் பிணைப்பு"),
                ],
                "In $\\text{NaCl}$, Na transfers 1 electron to Cl forming $\\text{Na}^+$ and $\\text{Cl}^-$ held by electrostatic attraction (ionic bond).",
                "$\\text{NaCl}$-இல் சோடியம் 1 எலக்ட்ரானை குளோரினுக்கு வழங்குவதால் $\\text{Na}^+$ மற்றும் $\\text{Cl}^-$ அயனிகளுக்கிடையே அயனிப் பிணைப்பு உருவாகிறது.",
            ),
            (
                "A chemical bond formed by mutual sharing of electron pairs between two non-metal atoms (e.g., $\\text{CH}_4$, $\\text{O}_2$) is called:",
                "இரு அலோக அணுக்களுக்கிடையே எலக்ட்ரான் இணைகளைப் பகிர்ந்து கொள்வதால் உருவாகும் பிணைப்பு (எ.கா., $\\text{CH}_4$):",
                "Covalent bond",
                "சகப்பிணைப்பு (Covalent bond)",
                [
                    ("Ionic bond", "அயனிப் பிணைப்பு"),
                    ("Metallic bond", "உலோகப் பிணைப்பு"),
                    ("Van der Waals force", "வான்டர்வால்ஸ் விசை"),
                ],
                "Covalent bonds involve mutual sharing of valence electrons so each atom attains a stable noble-gas configuration.",
                "அணுக்கள் தங்களுக்குள் எலக்ட்ரான்களைப் பகிர்ந்து நிலைத்த அமைப்பைப் பெறும்போது சகப்பிணைப்பு உருவாகிறது.",
            ),
            (
                "In the ammonium ion ($\\text{NH}_4^+$), the bond formed between $\\text{NH}_3$ and $\\text{H}^+$ where both shared electrons come from nitrogen is a:",
                "அம்மோனியம் அயனியில் ($\\text{NH}_4^+$), நைட்ரஜன் மட்டுமே எலக்ட்ரான் இணையை வழங்கி $\\text{H}^+$-உடன் உருவாக்கும் பிணைப்பு:",
                "Coordinate covalent (dative) bond",
                "ஈதல் சகப்பிணைப்பு (Coordinate bond)",
                [
                    ("Ionic bond", "அயனிப் பிணைப்பு"),
                    ("Non-polar covalent bond", "முனைவற்ற சகப்பிணைப்பு"),
                    ("Hydrogen bond", "ஹைட்ரஜன் பிணைப்பு"),
                ],
                "In a coordinate bond, one atom (donor) donates a lone pair of electrons to an electron-deficient acceptor atom/ion.",
                "ஒரு அணு மட்டுமே தனித்த எலக்ட்ரான் இணையை வழங்கி மற்றொரு அணுவுடன் பகிர்ந்து கொள்ளும் பிணைப்பு ஈதல் சகப்பிணைப்பு ஆகும்.",
            ),
            (
                "Why does water ($\\text{H}_2\\text{O}$) have an unusually high boiling point ($100^\\circ\\text{C}$) compared to $\\text{H}_2\\text{S}$ (a gas)?",
                "$\\text{H}_2\\text{S}$ வாயுவாக உள்ள நிலையில் நீர் ($\\text{H}_2\\text{O}$) அதிக கொதிநிலை ($100^\\circ\\text{C}$) கொண்டிருக்கக் காரணம் என்ன?",
                "Intermolecular hydrogen bonding in water",
                "நீர் மூலக்கூறுகளுக்கிடையேயான ஹைட்ரஜன் பிணைப்பு",
                [
                    ("Higher molar mass of water", "நீரின் அதிக மோலார் நிறை"),
                    ("Ionic bonding in water", "நீரில் உள்ள அயனிப் பிணைப்பு"),
                    ("Presence of triple bonds", "முப்பிணைப்பு இருப்பதால்"),
                ],
                "Strong electronegativity of oxygen creates intermolecular hydrogen bonds between $\\text{H}_2\\text{O}$ molecules, raising its boiling point.",
                "ஆக்ஸிஜனின் அதிக எலக்ட்ரான் கவர்தன்மையால் நீர் மூலக்கூறுகளுக்கிடையே ஹைட்ரஜன் பிணைப்பு உருவாகி கொதிநிலையை உயர்த்துகிறது.",
            ),
            (
                "How many covalent bonds exist between the two nitrogen atoms in a nitrogen molecule ($\\text{N}_2$)?",
                "நைட்ரஜன் மூலக்கூறில் ($\\text{N}_2$) இரு நைட்ரஜன் அணுக்களுக்கு இடையே எத்தனை சகப்பிணைப்புகள் உள்ளன?",
                "$3$ (Triple covalent bond, $\\text{N}\\equiv\\text{N}$)",
                "$3$ (முப்பிணைப்பு, $\\text{N}\\equiv\\text{N}$)",
                [
                    ("$1$ (Single bond)", "$1$ (ஒற்றைப் பிணைப்பு)"),
                    ("$2$ (Double bond)", "$2$ (இரட்டைப் பிணைப்பு)"),
                    ("$4$ (Quadruple bond)", "$4$ (நான்கு பிணைப்பு)"),
                ],
                "Each nitrogen atom has 5 valence electrons and shares 3 electrons with the other to form a strong triple bond ($\\text{N}\\equiv\\text{N}$).",
                "ஒவ்வொரு நைட்ரஜன் அணுவும் 3 எலக்ட்ரான்களைப் பகிர்ந்து வலுவான முப்பிணைப்பை ($\\text{N}\\equiv\\text{N}$) உருவாக்குகிறது.",
            ),
        ],
    )

    # --- 4. Acids, Bases & Salts ---
    _add_batch(
        qs,
        "Acids, Bases and Salts",
        "Samacheer Kalvi Class 9 Science - Ch. 14: Acids, Bases and Salts",
        [
            (
                "What is the chemical name and formula of Baking Soda?",
                "சமையல் சோடாவின் (Baking Soda) வேதிப்பெயர் மற்றும் வாய்ப்பாடு என்ன?",
                "Sodium bicarbonate ($\\text{NaHCO}_3$)",
                "சோடியம் பைகார்பனேட் ($\\text{NaHCO}_3$)",
                [
                    ("Sodium carbonate ($\\text{Na}_2\\text{CO}_3\\cdot 10\\text{H}_2\\text{O}$)", "சோடியம் கார்பனேட் ($\\text{Na}_2\\text{CO}_3\\cdot 10\\text{H}_2\\text{O}$)"),
                    ("Sodium hydroxide ($\\text{NaOH}$)", "சோடியம் ஹைட்ராக்சைடு ($\\text{NaOH}$)"),
                    ("Calcium oxychloride ($\\text{CaOCl}_2$)", "கால்சியம் ஆக்ஸிகுளோரைடு ($\\text{CaOCl}_2$)"),
                ],
                "Baking soda is sodium hydrogen carbonate ($\\text{NaHCO}_3$); washing soda is $\\text{Na}_2\\text{CO}_3\\cdot 10\\text{H}_2\\text{O}$.",
                "சமையல் சோடா என்பது சோடியம் பைகார்பனேட் ($\\text{NaHCO}_3$); சலவை சோடா என்பது $\\text{Na}_2\\text{CO}_3\\cdot 10\\text{H}_2\\text{O}$.",
            ),
            (
                "What is the chemical formula of Washing Soda?",
                "சலவை சோடாவின் (Washing Soda) வேதி வாய்ப்பாடு என்ன?",
                "$\\text{Na}_2\\text{CO}_3\\cdot 10\\text{H}_2\\text{O}$",
                "$\\text{Na}_2\\text{CO}_3\\cdot 10\\text{H}_2\\text{O}$",
                [
                    ("$\\text{NaHCO}_3$", "$\\text{NaHCO}_3$"),
                    ("$\\text{NaOH}$", "$\\text{NaOH}$"),
                    ("$\\text{CaCO}_3$", "$\\text{CaCO}_3$"),
                ],
                "Washing soda is sodium carbonate decahydrate ($\\text{Na}_2\\text{CO}_3\\cdot 10\\text{H}_2\\text{O}$), used to remove permanent hardness of water.",
                "சலவை சோடா என்பது சோடியம் கார்பனேட் டெக்காஹைட்ரேட் ($\\text{Na}_2\\text{CO}_3\\cdot 10\\text{H}_2\\text{O}$); நீரின் நிரந்தரக் கடினத்தன்மையை நீக்கப் பயன்படுகிறது.",
            ),
            (
                "What is the chemical name and formula of Bleaching Powder?",
                "சலவைத் தூளின் (Bleaching Powder) வேதிப்பெயர் மற்றும் வாய்ப்பாடு என்ன?",
                "Calcium oxychloride ($\\text{CaOCl}_2$)",
                "கால்சியம் ஆக்ஸிகுளோரைடு ($\\text{CaOCl}_2$)",
                [
                    ("Calcium carbonate ($\\text{CaCO}_3$)", "கால்சியம் கார்பனேட் ($\\text{CaCO}_3$)"),
                    ("Calcium hydroxide ($\\text{Ca(OH)}_2$)", "கால்சியம் ஹைட்ராக்சைடு ($\\text{Ca(OH)}_2$)"),
                    ("Calcium sulphate ($\\text{CaSO}_4$)", "கால்சியம் சல்பேட் ($\\text{CaSO}_4$)"),
                ],
                "Bleaching powder ($\\text{CaOCl}_2$) is prepared by passing chlorine gas over dry slaked lime $\\text{Ca(OH)}_2$.",
                "உலர்ந்த நீற்றிய சுண்ணாம்பின் மீது குளோரின் வாயுவைச் செலுத்தும்போது சலவைத் தூள் ($\\text{CaOCl}_2$) கிடைக்கிறது.",
            ),
            (
                "What is the chemical formula of Plaster of Paris?",
                "பாரிஸ் சாந்தின் (Plaster of Paris) வேதி வாய்ப்பாடு என்ன?",
                "$\\text{CaSO}_4\\cdot\\frac{1}{2}\\text{H}_2\\text{O}$",
                "$\\text{CaSO}_4\\cdot\\frac{1}{2}\\text{H}_2\\text{O}$",
                [
                    ("$\\text{CaSO}_4\\cdot 2\\text{H}_2\\text{O}$", "$\\text{CaSO}_4\\cdot 2\\text{H}_2\\text{O}$"),
                    ("$\\text{CuSO}_4\\cdot 5\\text{H}_2\\text{O}$", "$\\text{CuSO}_4\\cdot 5\\text{H}_2\\text{O}$"),
                    ("$\\text{MgSO}_4\\cdot 7\\text{H}_2\\text{O}$", "$\\text{MgSO}_4\\cdot 7\\text{H}_2\\text{O}$"),
                ],
                "Plaster of Paris is calcium sulphate hemihydrate ($\\text{CaSO}_4\\cdot\\frac{1}{2}\\text{H}_2\\text{O}$), obtained by heating gypsum ($\\text{CaSO}_4\\cdot 2\\text{H}_2\\text{O}$) at $373\\text{ K}$.",
                "ஜிப்சத்தை ($\\text{CaSO}_4\\cdot 2\\text{H}_2\\text{O}$) வெப்பப்படுத்தும்போது பாரிஸ் சாந்து ($\\text{CaSO}_4\\cdot\\frac{1}{2}\\text{H}_2\\text{O}$) கிடைக்கிறது.",
            ),
            (
                "Blue Vitriol is the common name of which hydrated salt?",
                "நீல விட்ரியால் (மயில் துத்தம்) என்பது எந்த நீரேறிய உப்பின் பொதுப்பெயர்?",
                "Copper(II) sulphate pentahydrate ($\\text{CuSO}_4\\cdot 5\\text{H}_2\\text{O}$)",
                "தாமிர சல்பேட் பென்டாஹைட்ரேட் ($\\text{CuSO}_4\\cdot 5\\text{H}_2\\text{O}$)",
                [
                    ("Ferrous sulphate ($\\text{FeSO}_4\\cdot 7\\text{H}_2\\text{O}$)", "ஃபெரஸ் சல்பேட் ($\\text{FeSO}_4\\cdot 7\\text{H}_2\\text{O}$)"),
                    ("Zinc sulphate ($\\text{ZnSO}_4\\cdot 7\\text{H}_2\\text{O}$)", "துத்தநாக சல்பேட் ($\\text{ZnSO}_4\\cdot 7\\text{H}_2\\text{O}$)"),
                    ("Magnesium sulphate ($\\text{MgSO}_4\\cdot 7\\text{H}_2\\text{O}$)", "மெக்னீசியம் சல்பேட் ($\\text{MgSO}_4\\cdot 7\\text{H}_2\\text{O}$)"),
                ],
                "Blue vitriol is $\\text{CuSO}_4\\cdot 5\\text{H}_2\\text{O}$; green vitriol is $\\text{FeSO}_4\\cdot 7\\text{H}_2\\text{O}$; Epsom salt is $\\text{MgSO}_4\\cdot 7\\text{H}_2\\text{O}$.",
                "நீல விட்ரியால் $\\text{CuSO}_4\\cdot 5\\text{H}_2\\text{O}$, பச்சை விட்ரியால் $\\text{FeSO}_4\\cdot 7\\text{H}_2\\text{O}$, எப்சம் உப்பு $\\text{MgSO}_4\\cdot 7\\text{H}_2\\text{O}$ ஆகும்.",
            ),
            (
                "Aqua Regia (Royal Water), capable of dissolving gold and platinum, is a freshly prepared mixture of:",
                "தங்கம் மற்றும் பிளாட்டினத்தைக் கரைக்கக் கூடிய இராஜ திராவகம் (Aqua Regia) என்பது எதன் கலவை?",
                "3 parts conc. $\\text{HCl}$ and 1 part conc. $\\text{HNO}_3$ ($3:1$)",
                "3 பங்கு அடர் $\\text{HCl}$ மற்றும் 1 பங்கு அடர் $\\text{HNO}_3$ ($3:1$)",
                [
                    ("1 part conc. $\\text{HCl}$ and 3 parts conc. $\\text{HNO}_3$", "1 பங்கு அடர் $\\text{HCl}$ மற்றும் 3 பங்கு அடர் $\\text{HNO}_3$"),
                    ("3 parts conc. $\\text{H}_2\\text{SO}_4$ and 1 part conc. $\\text{HNO}_3$", "3 பங்கு அடர் $\\text{H}_2\\text{SO}_4$ மற்றும் 1 பங்கு அடர் $\\text{HNO}_3$"),
                    ("Equal parts of $\\text{HCl}$ and $\\text{H}_2\\text{SO}_4$", "சம அளவு $\\text{HCl}$ மற்றும் $\\text{H}_2\\text{SO}_4$"),
                ],
                "Aqua regia is a $3:1$ molar mixture of concentrated hydrochloric acid ($\\text{HCl}$) and concentrated nitric acid ($\\text{HNO}_3$).",
                "இராஜ திராவகம் என்பது அடர் ஹைட்ரோகுளோரிக் அமிலம் மற்றும் அடர் நைட்ரிக் அமிலம் $3:1$ என்ற விகிதத்தில் கலந்த கலவையாகும்.",
            ),
            (
                "What colour does phenolphthalein indicator turn in a basic (alkaline) solution?",
                "காரக் கரைசலில் பினாப்தலீன் நிறங்காட்டி எந்த நிறமாக மாறும்?",
                "Pink",
                "இளஞ்சிவப்பு (Pink)",
                [
                    ("Colourless", "நிறமற்றது"),
                    ("Yellow", "மஞ்சள்"),
                    ("Red", "சிவப்பு"),
                ],
                "Phenolphthalein is colourless in acidic/neutral media and turns pink in basic solutions.",
                "பினாப்தலீன் அமிலக் கரைசலில் நிறமற்றதாகவும், காரக் கரைசலில் இளஞ்சிவப்பு நிறமாகவும் மாறும்.",
            ),
            (
                "Which acid is called the 'King of Chemicals' due to its vast industrial applications?",
                "அதிக தொழிற்சாலைப் பயன்பாடுகள் கொண்டதால் 'வேதிப்பொருட்களின் அரசன்' என அழைக்கப்படும் அமிலம் எது?",
                "Sulphuric acid ($\\text{H}_2\\text{SO}_4$)",
                "கந்தக அமிலம் ($\\text{H}_2\\text{SO}_4$)",
                [
                    ("Hydrochloric acid ($\\text{HCl}$)", "ஹைட்ரோகுளோரிக் அமிலம் ($\\text{HCl}$)"),
                    ("Nitric acid ($\\text{HNO}_3$)", "நைட்ரிக் அமிலம் ($\\text{HNO}_3$)"),
                    ("Acetic acid ($\\text{CH}_3\\text{COOH}$)", "அசிட்டிக் அமிலம் ($\\text{CH}_3\\text{COOH}$)"),
                ],
                "Sulphuric acid ($\\text{H}_2\\text{SO}_4$) is used in fertilizers, batteries, dyes, and manufacturing, earning the title 'King of Chemicals'.",
                "உரங்கள், மின்கலன்கள் மற்றும் பல தொழிற்சாலைகளில் பயன்படுவதால் கந்தக அமிலம் ($\\text{H}_2\\text{SO}_4$) 'வேதிப்பொருட்களின் அரசன்' எனப்படுகிறது.",
            ),
            (
                "Which organic acid is present in curd (sour milk)?",
                "தயிரில் (புளித்த பாலில்) காணப்படும் கரிம அமிலம் எது?",
                "Lactic acid",
                "லாக்டிக் அமிலம்",
                [
                    ("Citric acid", "சிட்ரிக் அமிலம்"),
                    ("Tartaric acid", "டார்டாரிக் அமிலம்"),
                    ("Oxalic acid", "ஆக்ஸாலிக் அமிலம்"),
                ],
                "Lactic acid is in curd; citric acid in lemon; tartaric acid in tamarind/grapes; oxalic acid in tomato; malic acid in apple.",
                "தயிரில் லாக்டிக் அமிலம், எலுமிச்சையில் சிட்ரிக் அமிலம், புளியில் டார்டாரிக் அமிலம், தக்காளியில் ஆக்ஸாலிக் அமிலம் உள்ளது.",
            ),
            (
                "What is the normal pH range of human blood?",
                "மனித இரத்தத்தின் இயல்பான pH மதிப்பு என்ன?",
                "$7.35$ to $7.45$ (slightly alkaline)",
                "$7.35$ முதல் $7.45$ வரை (சற்று காரத்தன்மை)",
                [
                    ("$5.5$ to $6.0$", "$5.5$ முதல் $6.0$ வரை"),
                    ("$2.0$ to $3.0$", "$2.0$ முதல் $3.0$ வரை"),
                    ("$8.5$ to $9.5$", "$8.5$ முதல் $9.5$ வரை"),
                ],
                "Human blood is slightly alkaline with a tightly regulated pH of $7.35$–$7.45$.",
                "மனித இரத்தம் சற்று காரத்தன்மை உடையது; இதன் pH மதிப்பு $7.35$ முதல் $7.45$ வரை இருக்கும்.",
            ),
            (
                "Which acid is injected by red ants and stinging nettles?",
                "சிவப்பு எறும்பின் கொடுக்கிலும் நெட்டில் இலையிலும் உள்ள அமிலம் எது?",
                "Formic acid (Methanoic acid, $\\text{HCOOH}$)",
                "ஃபார்மிக் அமிலம் (மெத்தனாயிக் அமிலம், $\\text{HCOOH}$)",
                [
                    ("Acetic acid", "அசிட்டிக் அமிலம்"),
                    ("Malic acid", "மாலிக் அமிலம்"),
                    ("Butyric acid", "பியூட்டைரிக் அமிலம்"),
                ],
                "Ant stings inject formic acid ($\\text{HCOOH}$), which can be neutralized by rubbing mild bases like baking soda.",
                "எறும்பு கடிக்கும்போது ஃபார்மிக் அமிலம் ($\\text{HCOOH}$) உடலில் செலுத்தப்படுகிறது; இதனை சமையல் சோடா கொண்டு நடுநிலையாக்கலாம்.",
            ),
            (
                "When an acid reacts with a base to form salt and water, the reaction is called:",
                "அமிலமும் காரமும் வினைபுரிந்து உப்பும் நீரும் உருவாகும் வினை எவ்வாறு அழைக்கப்படுகிறது?",
                "Neutralization reaction",
                "நடுநிலையாக்கல் வினை (Neutralization)",
                [
                    ("Saponification", "சோப்பாக்கல் வினை"),
                    ("Esterification", "எஸ்டராக்கல் வினை"),
                    ("Sublimation", "பதங்கமாதல்"),
                ],
                "$\text{Acid} + \text{Base} \\rightarrow \text{Salt} + \text{Water}$ (e.g., $\\text{HCl} + \\text{NaOH} \\rightarrow \\text{NaCl} + \\text{H}_2\\text{O}$) is neutralization.",
                "அமிலம் + காரம் $\\rightarrow$ உப்பு + நீர் என்பது நடுநிலையாக்கல் வினை ஆகும்.",
            ),
        ],
    )

    # --- 5. Metals, Non-metals & Metallurgy (Ores & Alloys) ---
    _add_batch(
        qs,
        "Periodic Classification of Elements",
        "Samacheer Kalvi Class 10 Science - Ch. 8: Periodic Classification of Elements",
        [
            (
                "Bauxite ($\\text{Al}_2\\text{O}_3\\cdot 2\\text{H}_2\\text{O}$) is the chief ore of which metal?",
                "பாக்சைட் ($\\text{Al}_2\\text{O}_3\\cdot 2\\text{H}_2\\text{O}$) என்பது எந்த உலோகத்தின் முக்கியத் தாது?",
                "Aluminium",
                "அலுமினியம்",
                [
                    ("Iron", "இரும்பு"),
                    ("Copper", "தாமிரம்"),
                    ("Zinc", "துத்தநாகம்"),
                ],
                "Aluminium is extracted from bauxite ore via Baeyer's process and Hall-Heroult electrolytic reduction.",
                "பாக்சைட் தாதுவிலிருந்து பேயர் முறை மற்றும் ஹால்-ஹெரால்ட் மின்னாற்பகுப்பு மூலம் அலுமினியம் பிரித்தெடுக்கப்படுகிறது.",
            ),
            (
                "Haematite ($\\text{Fe}_2\\text{O}_3$) and Magnetite ($\\text{Fe}_3\\text{O}_4$) are important ores of:",
                "ஹேமடைட் ($\\text{Fe}_2\\text{O}_3$) மற்றும் மேக்னடைட் ($\\text{Fe}_3\\text{O}_4$) ஆகியவை எந்த உலோகத்தின் தாதுக்கள்?",
                "Iron",
                "இரும்பு (Iron)",
                [
                    ("Copper", "தாமிரம்"),
                    ("Lead", "ஈயம்"),
                    ("Mercury", "பாதரசம்"),
                ],
                "Haematite ($\\text{Fe}_2\\text{O}_3$) is the principal oxide ore of iron, smelted in a blast furnace.",
                "ஹேமடைட் மற்றும் மேக்னடைட் இரும்பின் ஆக்சைடு தாதுக்கள்; இவை ஊதுலையில் உருக்கிப் பிரித்தெடுக்கப்படுகின்றன.",
            ),
            (
                "Cinnabar ($\\text{HgS}$) is the chief ore of which metal?",
                "சின்னபார் ($\\text{HgS}$) என்பது எந்த உலோகத்தின் முக்கியத் தாது?",
                "Mercury",
                "பாதரசம் (Mercury)",
                [
                    ("Silver", "வெள்ளி"),
                    ("Lead", "ஈயம்"),
                    ("Copper", "தாமிரம்"),
                ],
                "Cinnabar (mercuric sulphide, $\\text{HgS}$) is roasted in air to extract liquid mercury.",
                "சின்னபார் (மெர்க்குரிக் சல்பைடு, $\\text{HgS}$) பாதரசத்தின் முக்கிய சல்பைடு தாதுவாகும்.",
            ),
            (
                "Galena ($\\text{PbS}$) is the principal ore of:",
                "கலீனா ($\\text{PbS}$) என்பது எந்த உலோகத்தின் முக்கியத் தாது?",
                "Lead",
                "ஈயம் (Lead)",
                [
                    ("Tin", "வெள்ளீயம்"),
                    ("Zinc", "துத்தநாகம்"),
                    ("Iron", "இரும்பு"),
                ],
                "Galena (lead sulphide, $\\text{PbS}$) is concentrated by froth flotation to extract lead.",
                "கலீனா (லெட் சல்பைடு, $\\text{PbS}$) ஈயத்தின் முக்கியத் தாதுவாகும்.",
            ),
            (
                "Copper pyrites ($\\text{CuFeS}_2$) is concentrated by which metallurgical process?",
                "காப்பர் பைரைட் ($\\text{CuFeS}_2$) தாது எந்த அடர்ப்பித்தல் முறையால் அடர்ப்பிக்கப்படுகிறது?",
                "Froth flotation process",
                "நுரை மிதப்பு முறை (Froth flotation)",
                [
                    ("Hydraulic washing", "புவியீர்ப்பு முறை"),
                    ("Magnetic separation", "காந்தப் பிரிப்பு முறை"),
                    ("Chemical leaching", "வேதிக்கழுவுதல்"),
                ],
                "Sulphide ores like copper pyrites, galena, and zinc blende are preferentially wetted by pine oil and concentrated by froth flotation.",
                "காப்பர் பைரைட் போன்ற சல்பைடு தாதுக்கள் பைன் எண்ணெய் உதவியுடன் நுரை மிதப்பு முறையில் அடர்ப்பிக்கப்படுகின்றன.",
            ),
            (
                "Brass is an alloy of which two metals?",
                "பித்தளை (Brass) என்பது எந்த இரு உலோகங்களின் உலோகக் கலவை?",
                "Copper and Zinc ($\\text{Cu} + \\text{Zn}$)",
                "தாமிரம் மற்றும் துத்தநாகம் ($\\text{Cu} + \\text{Zn}$)",
                [
                    ("Copper and Tin ($\\text{Cu} + \\text{Sn}$)", "தாமிரம் மற்றும் வெள்ளீயம் ($\\text{Cu} + \\text{Sn}$)"),
                    ("Lead and Tin ($\\text{Pb} + \\text{Sn}$)", "ஈயம் மற்றும் வெள்ளீயம் ($\\text{Pb} + \\text{Sn}$)"),
                    ("Iron and Chromium ($\\text{Fe} + \\text{Cr}$)", "இரும்பு மற்றும் குரோமியம் ($\\text{Fe} + \\text{Cr}$)"),
                ],
                "Brass is $\\text{Cu} + \\text{Zn}$, whereas Bronze is $\\text{Cu} + \\text{Sn}$ (copper and tin).",
                "பித்தளை என்பது தாமிரம் + துத்தநாகம் ($\\text{Cu} + \\text{Zn}$); வெண்கலம் என்பது தாமிரம் + வெள்ளீயம் ($\\text{Cu} + \\text{Sn}$).",
            ),
            (
                "Bronze, used for statues and medals, is an alloy of:",
                "சிலைகள் மற்றும் பதக்கங்கள் செய்யப் பயன்படும் வெண்கலம் (Bronze) எதன் உலோகக் கலவை?",
                "Copper and Tin ($\\text{Cu} + \\text{Sn}$)",
                "தாமிரம் மற்றும் வெள்ளீயம் ($\\text{Cu} + \\text{Sn}$)",
                [
                    ("Copper and Zinc", "தாமிரம் மற்றும் துத்தநாகம்"),
                    ("Aluminium and Magnesium", "அலுமினியம் மற்றும் மெக்னீசியம்"),
                    ("Lead and Antimony", "ஈயம் மற்றும் ஆன்டிமனி"),
                ],
                "Bronze consists of copper ($\\approx 90\\%$) and tin ($\\approx 10\\%$), known for hardness and corrosion resistance.",
                "வெண்கலம் தாமிரம் மற்றும் வெள்ளீயம் சேர்ந்த கலவையாகும்.",
            ),
            (
                "Stainless steel is resistant to rusting because iron is alloyed with:",
                "துருப்பிடிக்காத எஃகு (Stainless steel) துருப்பிடிக்காமல் இருக்க இரும்புடன் சேர்க்கப்படும் உலோகங்கள் யாவை?",
                "Chromium and Nickel (with Carbon)",
                "குரோமியம் மற்றும் நிக்கல் (கார்பனுடன்)",
                [
                    ("Copper and Tin", "தாமிரம் மற்றும் வெள்ளீயம்"),
                    ("Zinc and Lead", "துத்தநாகம் மற்றும் ஈயம்"),
                    ("Aluminium and Magnesium", "அலுமினியம் மற்றும் மெக்னீசியம்"),
                ],
                "Stainless steel contains $\\text{Fe}$, $\\text{Cr}$ ($\\sim 18\\%$), $\\text{Ni}$ ($\\sim 8\\%$), and small $\\text{C}$; chromium forms a passive oxide film.",
                "துருப்பிடிக்காத எஃகில் இரும்புடன் குரோமியம், நிக்கல் மற்றும் சிறிதளவு கார்பன் சேர்க்கப்படுகிறது.",
            ),
            (
                "Duralumin, a lightweight strong alloy used in aircraft bodies, is primarily composed of:",
                "விமானத்தின் பாகங்கள் செய்யப் பயன்படும் லேசான வலிமையான டியூராலுமின் (Duralumin) உலோகக் கலவையின் முதன்மை உலோகம் எது?",
                "Aluminium ($\\text{Al}, \\text{Cu}, \\text{Mg}, \\text{Mn}$)",
                "அலுமினியம் ($\\text{Al}, \\text{Cu}, \\text{Mg}, \\text{Mn}$)",
                [
                    ("Iron", "இரும்பு"),
                    ("Copper", "தாமிரம்"),
                    ("Lead", "ஈயம்"),
                ],
                "Duralumin is an aluminium alloy ($\\text{Al} \\approx 95\\%$) with $\\text{Cu}$, $\\text{Mg}$, and $\\text{Mn}$, combining low density with high strength.",
                "டியூராலுமின் அலுமினியத்தை முதன்மையாகக் கொண்ட ($\\text{Al}, \\text{Cu}, \\text{Mg}, \\text{Mn}$) இலகுவான வலுவான உலோகக் கலவையாகும்.",
            ),
            (
                "An alloy in which one of the constituent metals is mercury is called:",
                "பாதரசத்துடன் மற்றொரு உலோகம் சேர்ந்த உலோகக் கலவை எவ்வாறு அழைக்கப்படுகிறது?",
                "Amalgam",
                "இரசக்கலவை (Amalgam)",
                [
                    ("Solder", "பற்றாசு"),
                    ("Flux", "இளக்கி"),
                    ("Slag", "கசடு"),
                ],
                "An amalgam is an alloy of mercury with another metal (e.g., silver-tin amalgam used in dental fillings).",
                "பாதரசத்துடன் பிற உலோகங்கள் சேர்ந்த கலவை இரசக்கலவை (Amalgam) எனப்படும் (எ.கா., பல் அடைக்கப் பயன்படும் வெள்ளி-வெள்ளீய இரசக்கலவை).",
            ),
            (
                "Coating iron sheets with a thin layer of zinc to prevent rusting is known as:",
                "இரும்பு துருப்பிடிப்பதைத் தடுக்க அதன் மீது துத்தநாகப் பூச்சு பூசும் முறை எவ்வாறு அழைக்கப்படுகிறது?",
                "Galvanization",
                "நாகமுலாம் பூசுதல் (Galvanization)",
                [
                    ("Vulcanization", "வல்கனைசேஷன்"),
                    ("Annealing", "பதப்படுத்துதல்"),
                    ("Smelting", "உருக்குதல்"),
                ],
                "Galvanization protects iron both as a barrier and by sacrificial cathodic protection since zinc is more reactive than iron.",
                "இரும்பின் மீது துத்தநாகம் பூசும் முறை நாகமுலாம் பூசுதல் எனப்படும்; இது இரும்பு துருப்பிடிப்பதைத் தடுக்கிறது.",
            ),
        ],
    )

    # --- 6. Solutions & Colloids ---
    _add_batch(
        qs,
        "Solutions",
        "Samacheer Kalvi Class 10 Science - Ch. 9: Solutions",
        [
            (
                "The scattering of a beam of light by colloidal particles, making the path of light visible, is called:",
                "கூழ்மத் துகள்களால் ஒளிக்கற்றை சிதறடிக்கப்பட்டு ஒளியின் பாதை தெளிவாகத் தெரியும் நிகழ்வு எது?",
                "Tyndall effect",
                "டிண்டால் விளைவு (Tyndall effect)",
                [
                    ("Brownian motion", "பிரௌனியன் இயக்கம்"),
                    ("Doppler effect", "டாப்ளர் விளைவு"),
                    ("Osmosis", "சவ்வூடுபரவல்"),
                ],
                "True solutions do not scatter light, whereas colloidal particles ($1$–$1000\\text{ nm}$) scatter light, exhibiting the Tyndall effect.",
                "உண்மைக் கரைசல்கள் ஒளியைச் சிதறடிக்காது; கூழ்மத் துகள்கள் ஒளியைச் சிதறடிக்கும் நிகழ்வு டிண்டால் விளைவு எனப்படும்.",
            ),
            (
                "Milk and butter are examples of which type of colloid?",
                "பால் மற்றும் வெண்ணெய் ஆகியவை எந்த வகை கூழ்மத்திற்கு எடுத்துக்காட்டுகள்?",
                "Emulsion (liquid in liquid)",
                "பால்மம் (திரவத்தில் திரவம்)",
                [
                    ("Aerosol", "தூசுப்படலம் (Aerosol)"),
                    ("Foam", "நுரை"),
                    ("Solid sol", "திடக் கூழ்மம்"),
                ],
                "An emulsion is a colloidal dispersion of one liquid in another immiscible liquid (e.g., oil droplets in water in milk).",
                "ஒரு திரவத்தில் மற்றொரு கலக்காத திரவம் சிதறடிக்கப்பட்ட கூழ்மம் பால்மம் (Emulsion) எனப்படும்.",
            ),
            (
                "According to Henry's law, the solubility of a gas in a liquid increases with:",
                "ஹென்றி விதியின்படி, ஒரு திரவத்தில் வாயுவின் கரைதிறன் எப்போது அதிகரிக்கும்?",
                "Increase in pressure and decrease in temperature",
                "அழுத்தம் அதிகரிக்கும்போதும் வெப்பநிலை குறையும்போதும்",
                [
                    ("Decrease in pressure and increase in temperature", "அழுத்தம் குறையும்போதும் வெப்பநிலை அதிகரிக்கும்போதும்"),
                    ("Increase in both pressure and temperature", "அழுத்தம் மற்றும் வெப்பநிலை இரண்டும் அதிகரிக்கும்போது"),
                    ("Decrease in both pressure and temperature", "அழுத்தம் மற்றும் வெப்பநிலை இரண்டும் குறையும்போது"),
                ],
                "Gas solubility in liquids is directly proportional to pressure (Henry's law) and inversely related to temperature (cold soda holds more $\\text{CO}_2$).",
                "அழுத்தம் அதிகரித்தால் திரவத்தில் வாயுவின் கரைதிறன் அதிகரிக்கும்; வெப்பநிலை குறைந்தாலும் கரைதிறன் அதிகரிக்கும்.",
            ),
            (
                "Substances like calcium chloride ($\\text{CaCl}_2$) and sodium hydroxide ($\\text{NaOH}$) that absorb moisture from air and dissolve in it are called:",
                "காற்றிலுள்ள ஈரப்பதத்தை உறிஞ்சி அதிலேயே கரையும் $\\text{CaCl}_2$, $\\text{NaOH}$ போன்ற பொருள்கள் எவ்வாறு அழைக்கப்படுகின்றன?",
                "Deliquescent substances",
                "ஈரம் உறிஞ்சிக் கரையும் பொருள்கள் (Deliquescent)",
                [
                    ("Hygroscopic substances", "ஈரம் உறிஞ்சும் பொருள்கள்"),
                    ("Efflorescent substances", "நீரிழக்கும் பொருள்கள்"),
                    ("Amorphous substances", "படிகமற்ற பொருள்கள்"),
                ],
                "Hygroscopic substances absorb moisture without dissolving (e.g., silica gel, conc. $\\text{H}_2\\text{SO}_4$), whereas deliquescent substances absorb enough moisture to dissolve into a liquid.",
                "ஈரம் உறிஞ்சும் பொருள்கள் கரையாமல் ஈரத்தை உறிஞ்சும்; ஆனால் ஈரம் உறிஞ்சிக் கரையும் பொருள்கள் (Deliquescent) ஈரத்தை உறிஞ்சி திரவமாக மாறும்.",
            ),
        ],
    )

    # --- 7. Types of Chemical Reactions ---
    _add_batch(
        qs,
        "Types of Chemical Reactions",
        "Samacheer Kalvi Class 10 Science - Ch. 10: Types of Chemical Reactions",
        [
            (
                "The reaction $\\text{Zn} + \\text{CuSO}_4 \\rightarrow \\text{ZnSO}_4 + \\text{Cu}$ is an example of:",
                "$\\text{Zn} + \\text{CuSO}_4 \\rightarrow \\text{ZnSO}_4 + \\text{Cu}$ என்பது எந்த வகை வேதிவினை?",
                "Single displacement reaction",
                "ஒற்றை இடப்பெயர்ச்சி வினை",
                [
                    ("Combination reaction", "கூடுகை வினை"),
                    ("Thermal decomposition", "வெப்பச் சிதைவு வினை"),
                    ("Double displacement reaction", "இரட்டை இடப்பெயர்ச்சி வினை"),
                ],
                "More reactive zinc displaces less reactive copper from copper sulphate solution.",
                "அதிக வினைத்திறன் கொண்ட துத்தநாகம், குறைந்த வினைத்திறன் கொண்ட தாமிரத்தை இடப்பெயர்ச்சி செய்கிறது.",
            ),
            (
                "Heating limestone ($\\text{CaCO}_3 \\xrightarrow{\\Delta} \\text{CaO} + \\text{CO}_2$) is an example of:",
                "சுண்ணாம்புக் கல்லை வெப்பப்படுத்துதல் ($\\text{CaCO}_3 \\xrightarrow{\\Delta} \\text{CaO} + \\text{CO}_2$) என்பது எந்த வகை வினை?",
                "Endothermic thermal decomposition",
                "வெப்பம் கொள் வெப்பச் சிதைவு வினை",
                [
                    ("Exothermic combination", "வெப்பம் உமிழ் கூடுகை வினை"),
                    ("Precipitation reaction", "வீழ்படிவாக்கல் வினை"),
                    ("Neutralization reaction", "நடுநிலையாக்கல் வினை"),
                ],
                "Calcium carbonate absorbs heat (endothermic) and breaks down into quicklime ($\\text{CaO}$) and carbon dioxide.",
                "கால்சியம் கார்பனேட் வெப்பத்தை உறிஞ்சி சுட்ட சுண்ணாம்பு மற்றும் கார்பன் டை ஆக்சைடாகச் சிதைவடைகிறது.",
            ),
            (
                "In a redox reaction, oxidation is defined in terms of electrons as:",
                "ஆக்ஸிஜனேற்ற-ஒடுக்க வினையில், எலக்ட்ரான்களின் அடிப்படையில் ஆக்ஸிஜனேற்றம் (Oxidation) என்பது:",
                "Loss of electrons",
                "எலக்ட்ரான்களை இழத்தல்",
                [
                    ("Gain of electrons", "எலக்ட்ரான்களை ஏற்றல்"),
                    ("Gain of hydrogen", "ஹைட்ரஜனை ஏற்றல்"),
                    ("Loss of oxygen", "ஆக்ஸிஜனை இழத்தல்"),
                ],
                "OIL RIG: Oxidation Is Loss of electrons; Reduction Is Gain of electrons.",
                "எலக்ட்ரான்களை இழப்பது ஆக்ஸிஜனேற்றம் (Oxidation); எலக்ட்ரான்களை ஏற்பது ஒடுக்கம் (Reduction) ஆகும்.",
            ),
            (
                "Why are packets of potato chips flushed with nitrogen gas?",
                "உருளைக்கிழங்கு சிப்ஸ் பாக்கெட்டுகளில் நைட்ரஜன் வாயு நிரப்பப்படுவதன் காரணம் என்ன?",
                "To prevent rancidity (oxidation of oils and fats)",
                "எண்ணெய் மற்றும் கொழுப்புகள் ஆக்ஸிஜனேற்றம் அடைந்து ஊசிப்போவதைத் (Rancidity) தடுக்க",
                [
                    ("To make chips sweeter", "சிப்ஸை இனிப்பாக்க"),
                    ("To increase weight", "எடையை அதிகரிக்க"),
                    ("To speed up fermentation", "நொதித்தலை விரைவுபடுத்த"),
                ],
                "Nitrogen is an inert gas that displaces oxygen and prevents fats/oils from oxidizing and becoming rancid.",
                "மந்த வாயுவான நைட்ரஜன் ஆக்ஸிஜனை அகற்றி எண்ணெய் ஆக்ஸிஜனேற்றம் அடைந்து கெட்டுப்போவதைத் தடுக்கிறது.",
            ),
            (
                "Respiration in living cells ($\\text{C}_6\\text{H}_{12}\\text{O}_6 + 6\\text{O}_2 \\rightarrow 6\\text{CO}_2 + 6\\text{H}_2\\text{O} + \\text{Energy}$) is an:",
                "உயிரினங்களில் நடைபெறும் சுவாசித்தல் ($\\text{C}_6\\text{H}_{12}\\text{O}_6 + 6\\text{O}_2 \\rightarrow 6\\text{CO}_2 + 6\\text{H}_2\\text{O} + \\text{ஆற்றல்}$) என்பது:",
                "Exothermic reaction",
                "வெப்பம் உமிழ் வினை (Exothermic)",
                [
                    ("Endothermic reaction", "வெப்பம் கொள் வினை"),
                    ("Photochemical decomposition", "ஒளிச்சிதைவு வினை"),
                    ("Double displacement reaction", "இரட்டை இடப்பெயர்ச்சி வினை"),
                ],
                "Cellular respiration releases energy (ATP and heat), so it is an exothermic process.",
                "சுவாசித்தலின் போது ஆற்றல் வெளியிடப்படுவதால் இது வெப்பம் உமிழ் வினை ஆகும்.",
            ),
        ],
    )

    # --- 8. Carbon & Organic Compounds ---
    _add_batch(
        qs,
        "Carbon and its Compounds",
        "Samacheer Kalvi Class 10 Science - Ch. 11: Carbon and its Compounds",
        [
            (
                "What is the general molecular formula of Alkanes, Alkenes, and Alkynes respectively?",
                "ஆல்கேன்கள், ஆல்கீன்கள் மற்றும் ஆல்கைன்களின் பொது வாய்ப்பாடுகள் முறையே யாவை?",
                "$\\text{C}_n\\text{H}_{2n+2},\\; \\text{C}_n\\text{H}_{2n},\\; \\text{C}_n\\text{H}_{2n-2}$",
                "$\\text{C}_n\\text{H}_{2n+2},\\; \\text{C}_n\\text{H}_{2n},\\; \\text{C}_n\\text{H}_{2n-2}$",
                [
                    ("$\\text{C}_n\\text{H}_{2n},\\; \\text{C}_n\\text{H}_{2n+2},\\; \\text{C}_n\\text{H}_{2n-2}$", "$\\text{C}_n\\text{H}_{2n},\\; \\text{C}_n\\text{H}_{2n+2},\\; \\text{C}_n\\text{H}_{2n-2}$"),
                    ("$\\text{C}_n\\text{H}_{2n-2},\\; \\text{C}_n\\text{H}_{2n},\\; \\text{C}_n\\text{H}_{2n+2}$", "$\\text{C}_n\\text{H}_{2n-2},\\; \\text{C}_n\\text{H}_{2n},\\; \\text{C}_n\\text{H}_{2n+2}$"),
                    ("$\\text{C}_n\\text{H}_{2n+1},\\; \\text{C}_n\\text{H}_{2n},\\; \\text{C}_n\\text{H}_{2n-1}$", "$\\text{C}_n\\text{H}_{2n+1},\\; \\text{C}_n\\text{H}_{2n},\\; \\text{C}_n\\text{H}_{2n-1}$"),
                ],
                "Alkanes (single bonds) are $\\text{C}_n\\text{H}_{2n+2}$, alkenes (one double bond) are $\\text{C}_n\\text{H}_{2n}$, and alkynes (one triple bond) are $\\text{C}_n\\text{H}_{2n-2}$.",
                "ஆல்கேன்கள் $\\text{C}_n\\text{H}_{2n+2}$, ஆல்கீன்கள் $\\text{C}_n\\text{H}_{2n}$, ஆல்கைன்கள் $\\text{C}_n\\text{H}_{2n-2}$ என்ற பொது வாய்ப்பாட்டைக் கொண்டுள்ளன.",
            ),
            (
                "Which functional group is present in aldehydes?",
                "ஆல்டிஹைடுகளில் (Aldehydes) காணப்படும் வினைச்செயல் தொகுதி எது?",
                "$-\\text{CHO}$",
                "$-\\text{CHO}$",
                [
                    ("$-\\text{OH}$", "$-\\text{OH}$"),
                    ("$-\\text{COOH}$", "$-\\text{COOH}$"),
                    ("$>\\text{C}=\\text{O}$ (ketone)", "$>\\text{C}=\\text{O}$ (கீட்டோன்)"),
                ],
                "$-\\text{CHO}$ is aldehyde, $-\\text{OH}$ is alcohol, $-\\text{COOH}$ is carboxylic acid, and $-\\text{CO}-$ is ketone.",
                "$-\\text{CHO}$ ஆல்டிஹைடு, $-\\text{OH}$ ஆல்கஹால், $-\\text{COOH}$ கார்பாக்சிலிக் அமிலம், $-\\text{CO}-$ கீட்டோன் ஆகும்.",
            ),
            (
                "What is the IUPAC name of $\\text{CH}_3\\text{COOH}$ (acetic acid)?",
                "$\\text{CH}_3\\text{COOH}$ (அசிட்டிக் அமிலம்)-இன் IUPAC பெயர் என்ன?",
                "Ethanoic acid",
                "எத்தனாயிக் அமிலம்",
                [
                    ("Methanoic acid", "மெத்தனாயிக் அமிலம்"),
                    ("Propanoic acid", "புரோப்பனாயிக் அமிலம்"),
                    ("Ethanol", "எத்தனால்"),
                ],
                "$\\text{CH}_3\\text{COOH}$ has 2 carbon atoms with a $-\\text{COOH}$ group, so its IUPAC name is ethanoic acid (5–8% aqueous solution is vinegar).",
                "இரண்டு கார்பன் அணுக்களும் $-\\text{COOH}$ தொகுதியும் கொண்டதால் இதன் IUPAC பெயர் எத்தனாயிக் அமிலம் ஆகும்.",
            ),
            (
                "Which allotrope of carbon is a good conductor of electricity due to free delocalized electrons?",
                "தனித்த எலக்ட்ரான்கள் உள்ளதால் மின்சாரத்தை நன்கு கடத்தும் கார்பனின் புறவேற்றுமை வடிவம் எது?",
                "Graphite",
                "கிராஃபைட்",
                [
                    ("Diamond", "வைரம்"),
                    ("Buckminsterfullerene ($\\text{C}_{60}$)", "புல்லரீன் ($\\text{C}_{60}$)"),
                    ("Charcoal", "மரக்கரி"),
                ],
                "In graphite, each carbon bonds to only 3 other carbons in hexagonal sheets, leaving 1 free electron per carbon to conduct electricity.",
                "கிராஃபைட்டில் ஒவ்வொரு கார்பனும் 3 கார்பன்களுடன் மட்டுமே பிணைந்துள்ளதால், எஞ்சிய 1 தனித்த எலக்ட்ரான் மின்சாரத்தைக் கடத்துகிறது.",
            ),
            (
                "Consecutive members of a homologous series differ in molecular formula by:",
                "படிவரிசைச் சேர்மங்களில் (Homologous series) அடுத்தடுத்த இரு சேர்மங்களுக்கு இடையேயான மூலக்கூறு வாய்ப்பாட்டு வேறுபாடு என்ன?",
                "$-\\text{CH}_2-$ group (molecular mass $14\\text{ u}$)",
                "$-\\text{CH}_2-$ தொகுதி (மூலக்கூறு நிறை $14\\text{ u}$)",
                [
                    ("$-\\text{CH}_3$ group ($15\\text{ u}$)", "$-\\text{CH}_3$ தொகுதி ($15\\text{ u}$)"),
                    ("$-\\text{OH}$ group ($17\\text{ u}$)", "$-\\text{OH}$ தொகுதி ($17\\text{ u}$)"),
                    ("$-\\text{C}_2\\text{H}_4-$ group ($28\\text{ u}$)", "$-\\text{C}_2\\text{H}_4-$ தொகுதி ($28\\text{ u}$)"),
                ],
                "Adjacent members of any homologous series differ by $-\\text{CH}_2-$ ($12 + 2 = 14\\text{ amu}$).",
                "படிவரிசைச் சேர்மங்களின் அடுத்தடுத்த உறுப்புகள் $-\\text{CH}_2-$ தொகுதியால் (நிறை $14\\text{ u}$) வேறுபடுகின்றன.",
            ),
            (
                "The reaction between ethanol and ethanoic acid in the presence of conc. $\\text{H}_2\\text{SO}_4$ produces a sweet-smelling compound called:",
                "அடர் $\\text{H}_2\\text{SO}_4$ முன்னிலையில் எத்தனால் மற்றும் எத்தனாயிக் அமிலம் வினைபுரிந்து உருவாகும் இனிய பழ வாசனை கொண்ட சேர்மம் எது?",
                "Ester (Ethyl ethanoate)",
                "எஸ்டர் (எத்தில் எத்தனோயேட்)",
                [
                    ("Soap", "சோப்பு"),
                    ("Aldehyde", "ஆல்டிஹைடு"),
                    ("Alkene", "ஆல்கீன்"),
                ],
                "Alcohol + Carboxylic acid $\\xrightarrow{\\text{conc. H}_2\\text{SO}_4}$ Ester + Water (Esterification).",
                "ஆல்கஹால் + கார்பாக்சிலிக் அமிலம் $\\rightarrow$ எஸ்டர் + நீர் (எஸ்டராக்கல் வினை).",
            ),
            (
                "Why are synthetic detergents more effective than soaps in hard water?",
                "கடின நீரில் சோப்பை விட டிடர்ஜென்ட்கள் (Detergents) சிறப்பாகச் செயல்படுவது ஏன்?",
                "Detergents do not form insoluble calcium/magnesium scum in hard water",
                "டிடர்ஜென்ட்கள் கடின நீரில் உள்ள $\\text{Ca}^{2+}, \\text{Mg}^{2+}$ அயனிகளுடன் கரையாத ஸ்கம் (Scum) உருவாக்காது",
                [
                    ("Detergents soften hard water by boiling", "டிடர்ஜென்ட்கள் நீரைக் கொதிக்க வைக்கும்"),
                    ("Soaps cannot dissolve in soft water", "சோப்புகள் மென்நீரில் கரையாது"),
                    ("Detergents are pure sodium salts of fatty acids", "டிடர்ஜென்ட்கள் கொழுப்பு அமிலங்களின் சோடியம் உப்புகள்"),
                ],
                "Soaps react with $\\text{Ca}^{2+}$ and $\\text{Mg}^{2+}$ in hard water to form insoluble scum, whereas sulphonate/sulphate salts in detergents remain soluble.",
                "சோப்பு கடின நீரில் உள்ள $\\text{Ca}^{2+}, \\text{Mg}^{2+}$ அயனிகளுடன் கரையாத வீழ்படிவை (Scum) உருவாக்கும்; ஆனால் டிடர்ஜென்ட்கள் உருவாக்காது.",
            ),
            (
                "The property of carbon atoms to link with one another to form long chains and rings is called:",
                "கார்பன் அணுக்கள் தங்களுக்குள் பிணைந்து நீண்ட சங்கிலிகள் மற்றும் வளையங்களை உருவாக்கும் பண்பு எவ்வாறு அழைக்கப்படுகிறது?",
                "Catenation",
                "சங்கிலித் தொடராக்கம் (Catenation)",
                [
                    ("Isomerism", "மாற்றியம்"),
                    ("Allotropy", "புறவேற்றுமை"),
                    ("Polymerization", "பலபடியாக்கல்"),
                ],
                "Catenation combined with tetravalency enables carbon to form millions of organic compounds.",
                "கார்பனின் நான்கு இணைதிறனும் சங்கிலித் தொடராக்கப் பண்பும் (Catenation) லட்சக்கணக்கான கரிமச் சேர்மங்கள் உருவாகக் காரணமாகின்றன.",
            ),
            (
                "What is the IUPAC name of $\\text{CH}_3-\\text{CH}_2-\\text{CH}_2-\\text{OH}$?",
                "$\\text{CH}_3-\\text{CH}_2-\\text{CH}_2-\\text{OH}$ சேர்மத்தின் IUPAC பெயர் என்ன?",
                "Propan-1-ol",
                "புரோப்பன்-1-ஆல் (Propan-1-ol)",
                [
                    ("Ethanol", "எத்தனால்"),
                    ("Butan-1-ol", "பியூட்டன்-1-ஆல்"),
                    ("Propanal", "புரோப்பனால்"),
                ],
                "A 3-carbon chain (prop-) with an $-\\text{OH}$ group at carbon-1 is named propan-1-ol.",
                "3 கார்பன் சங்கிலியில் முதல் கார்பனில் $-\\text{OH}$ தொகுதி உள்ளதால் இதன் IUPAC பெயர் புரோப்பன்-1-ஆல் ஆகும்.",
            ),
            (
                "Dehydration of ethanol ($\\text{C}_2\\text{H}_5\\text{OH}$) with excess conc. $\\text{H}_2\\text{SO}_4$ at $443\\text{ K}$ yields:",
                "எத்தனாலை ($\\text{C}_2\\text{H}_5\\text{OH}$) அதிக அளவு அடர் $\\text{H}_2\\text{SO}_4$ உடன் $443\\text{ K}$-இல் வெப்பப்படுத்தும்போது கிடைக்கும் விளைபொருள் எது?",
                "Ethene ($\\text{CH}_2=\\text{CH}_2$) and water",
                "ஈத்தீன் ($\\text{CH}_2=\\text{CH}_2$) மற்றும் நீர்",
                [
                    ("Ethane and hydrogen", "ஈத்தேன் மற்றும் ஹைட்ரஜன்"),
                    ("Ethanoic acid", "எத்தனாயிக் அமிலம்"),
                    ("Methane and $\\text{CO}_2$", "மீத்தேன் மற்றும் $\\text{CO}_2$"),
                ],
                "Conc. $\\text{H}_2\\text{SO}_4$ acts as a dehydrating agent, removing $\\text{H}_2\\text{O}$ from ethanol to form ethene.",
                "அடர் $\\text{H}_2\\text{SO}_4$ நீர் நீக்கியாகச் செயல்பட்டு எத்தனாலிலிருந்து நீரை நீக்கி ஈத்தீனை ($\\text{C}_2\\text{H}_4$) உருவாக்குகிறது.",
            ),
        ],
    )

    return qs


def _chemistry_more_conceptual_and_numericals() -> list[dict]:
    qs: list[dict] = []

    # --- Additional Chemistry Conceptual (30 Qs) ---
    _add_batch(
        qs,
        "Matter Around Us",
        "Samacheer Kalvi Class 8 Science - Ch. 9: Matter Around Us",
        [
            (
                "Which separation technique is used to separate a mixture of two miscible liquids with different boiling points (e.g., acetone and water)?",
                "வெவ்வேறு கொதிநிலை கொண்ட ஒன்றோடு ஒன்று கலக்கும் இரு திரவங்களைப் (எ.கா., அசிட்டோன் மற்றும் நீர்) பிரித்தெடுக்கப் பயன்படும் முறை எது?",
                "Fractional distillation",
                "பின்னக் காய்ச்சி வடித்தல் (Fractional distillation)",
                [
                    ("Filtration", "வடிகட்டுதல்"),
                    ("Sublimation", "பதங்கமாதல்"),
                    ("Decantation", "தெளிய வைத்து இறுத்தல்"),
                ],
                "Fractional distillation separates miscible liquids based on differences in their boiling points.",
                "கொதிநிலை வேறுபாட்டின் அடிப்படையில் கலக்கும் திரவங்களைப் பிரிக்க பின்னக் காய்ச்சி வடித்தல் பயன்படுகிறது.",
            ),
            (
                "Camphor, iodine, and ammonium chloride can be purified by which process?",
                "கற்பூரம், அயோடின் மற்றும் அம்மோனியம் குளோரைடு ஆகியவற்றைத் தூய்மைப்படுத்தப் பயன்படும் முறை எது?",
                "Sublimation",
                "பதங்கமாதல் (Sublimation)",
                [
                    ("Distillation", "காய்ச்சி வடித்தல்"),
                    ("Centrifugation", "மையவிலக்கு முறை"),
                    ("Chromatography", "வண்ணப்பிரிகை முறை"),
                ],
                "Sublimation converts a solid directly into vapour upon heating without passing through the liquid state.",
                "திடப்பொருளை வெப்பப்படுத்தும்போது திரவ நிலையை அடையாமல் நேரடியாக வாயுவாக மாறும் நிகழ்வு பதங்கமாதல் எனப்படும்.",
            ),
            (
                "Which technique is used to separate pigments from natural colours or drugs from blood?",
                "இயற்கை நிறமிகளைப் பிரிக்கவும், இரத்தத்திலிருந்து மருந்துப் பொருட்களைப் பிரிக்கவும் பயன்படும் முறை எது?",
                "Chromatography",
                "வண்ணப்பிரிகை முறை (Chromatography)",
                [
                    ("Crystallization", "படிகமாக்கல்"),
                    ("Evaporation", "ஆவியாதல்"),
                    ("Magnetic separation", "காந்தப் பிரிப்பு"),
                ],
                "Chromatography separates solutes dissolved in the same solvent based on differential adsorption/solubility.",
                "ஒரே கரைப்பானில் கரைந்துள்ள வெவ்வேறு பொருட்களை அவற்றின் உறிஞ்சப்படும் திறன் அடிப்படையில் வண்ணப்பிரிகை முறை பிரிக்கிறது.",
            ),
            (
                "Dry ice is the solid form of which compound?",
                "உலர் பனிக்கட்டி (Dry ice) என்பது எந்தச் சேர்மத்தின் திட வடிவம்?",
                "Carbon dioxide ($\\text{CO}_2$)",
                "கார்பன் டை ஆக்சைடு ($\\text{CO}_2$)",
                [
                    ("Water ($\\text{H}_2\\text{O}$)", "நீர் ($\\text{H}_2\\text{O}$)"),
                    ("Nitrogen ($\\text{N}_2$)", "நைட்ரஜன் ($\\text{N}_2$)"),
                    ("Ammonia ($\\text{NH}_3$)", "அம்மோனியா ($\\text{NH}_3$)"),
                ],
                "Solid $\\text{CO}_2$ is called dry ice because it sublimes directly into gas at $-78.5^\\circ\\text{C}$ without wetting.",
                "திட கார்பன் டை ஆக்சைடு உருகாமல் நேரடியாக வாயுவாக மாறுவதால் உலர் பனிக்கட்டி எனப்படுகிறது.",
            ),
            (
                "Which gas is evolved when dilute hydrochloric acid reacts with zinc metal?",
                "நீர்த்த ஹைட்ரோகுளோரிக் அமிலம் துத்தநாக உலோகத்துடன் வினைபுரியும்போது வெளியேறும் வாயு எது?",
                "Hydrogen ($\\text{H}_2$)",
                "ஹைட்ரஜன் ($\\text{H}_2$)",
                [
                    ("Oxygen ($\\text{O}_2$)", "ஆக்ஸிஜன் ($\\text{O}_2$)"),
                    ("Carbon dioxide ($\\text{CO}_2$)", "கார்பன் டை ஆக்சைடு ($\\text{CO}_2$)"),
                    ("Chlorine ($\\text{Cl}_2$)", "குளோரின் ($\\text{Cl}_2$)"),
                ],
                "$\\text{Zn} + 2\\text{HCl} \\rightarrow \\text{ZnCl}_2 + \\text{H}_2\\uparrow$; hydrogen gas burns with a characteristic 'pop' sound.",
                "$\\text{Zn} + 2\\text{HCl} \\rightarrow \\text{ZnCl}_2 + \\text{H}_2\\uparrow$; ஹைட்ரஜன் வாயு 'பாப்' என்ற ஒலியுடன் எரியும்.",
            ),
            (
                "Which gas turns freshly prepared lime water ($\\text{Ca(OH)}_2$) milky?",
                "தெளிந்த சுண்ணாம்பு நீரை ($\\text{Ca(OH)}_2$) பால் போல் மாற்றும் வாயு எது?",
                "Carbon dioxide ($\\text{CO}_2$)",
                "கார்பன் டை ஆக்சைடு ($\\text{CO}_2$)",
                [
                    ("Oxygen ($\\text{O}_2$)", "ஆக்ஸிஜன் ($\\text{O}_2$)"),
                    ("Hydrogen ($\\text{H}_2$)", "ஹைட்ரஜன் ($\\text{H}_2$)"),
                    ("Nitrogen ($\\text{N}_2$)", "நைட்ரஜன் ($\\text{N}_2$)"),
                ],
                "$\\text{Ca(OH)}_2 + \\text{CO}_2 \\rightarrow \\text{CaCO}_3\\downarrow + \\text{H}_2\\text{O}$; insoluble white calcium carbonate turns it milky.",
                "$\\text{Ca(OH)}_2 + \\text{CO}_2 \\rightarrow \\text{CaCO}_3\\downarrow + \\text{H}_2\\text{O}$; கரையாத வெண்மை நிற கால்சியம் கார்பனேட் உருவாவதால் பால் போல் மாறும்.",
            ),
            (
                "Permanent hardness of water is caused by dissolved:",
                "நீரின் நிரந்தரக் கடினத்தன்மைக்குக் காரணமான கரைந்த உப்புகள் யாவை?",
                "Chlorides and sulphates of calcium and magnesium",
                "கால்சியம் மற்றும் மெக்னீசியத்தின் குளோரைடுகள் மற்றும் சல்பேட்டுகள்",
                [
                    ("Bicarbonates of calcium and magnesium", "கால்சியம் மற்றும் மெக்னீசியம் பைகார்பனேட்டுகள்"),
                    ("Sodium chloride and potassium chloride", "சோடியம் குளோரைடு மற்றும் பொட்டாசியம் குளோரைடு"),
                    ("Carbonates of sodium", "சோடியம் கார்பனேட்டுகள்"),
                ],
                "Temporary hardness is caused by $\\text{Ca}/\\text{Mg}$ bicarbonates (removed by boiling); permanent hardness is caused by $\\text{Ca}/\\text{Mg}$ chlorides and sulphates.",
                "தற்காலிகக் கடினத்தன்மை பைகார்பனேட்டுகளாலும், நிரந்தரக் கடினத்தன்மை $\\text{Ca}, \\text{Mg}$ குளோரைடு மற்றும் சல்பேட்டுகளாலும் ஏற்படுகிறது.",
            ),
            (
                "Heating a carbonate ore strongly in the absence or limited supply of air to convert it into an oxide is called:",
                "கார்பனேட் தாதுவைக் காற்றில்லாச் சூழலில் அதிக வெப்பநிலையில் சூடாக்கி ஆக்சைடாக மாற்றும் முறை எது?",
                "Calcination",
                "காற்றில்லா வறுத்தல் (Calcination)",
                [
                    ("Roasting", "காற்றுள்ள வறுத்தல் (Roasting)"),
                    ("Smelting", "உருக்குதல்"),
                    ("Electrorefining", "மின்னாற்பகுப்புத் தூய்மையாக்கல்"),
                ],
                "Calcination heats carbonate/hydroxide ores without air; roasting heats sulphide ores in excess air.",
                "கார்பனேட் தாதுக்களைக் காற்றில்லா சூழலில் சூடாக்குவது காற்றில்லா வறுத்தல் (Calcination); சல்பைடு தாதுக்களைக் காற்றில் சூடாக்குவது வறுத்தல் (Roasting).",
            ),
            (
                "Which metal is stored under kerosene oil to prevent vigorous reaction with air and moisture?",
                "காற்று மற்றும் ஈரப்பதத்துடன் தீவிரமாக வினைபுரிவதைத் தடுக்க மண்ணெண்ணெயில் மூழ்க வைத்துப் பாதுகாக்கப்படும் உலோகம் எது?",
                "Sodium (and Potassium)",
                "சோடியம் (மற்றும் பொட்டாசியம்)",
                [
                    ("Magnesium", "மெக்னீசியம்"),
                    ("Iron", "இரும்பு"),
                    ("Copper", "தாமிரம்"),
                ],
                "Alkali metals like Na and K are extremely reactive and ignite spontaneously in air/water, so they are stored under kerosene.",
                "சோடியம் மற்றும் பொட்டாசியம் காற்று மற்றும் நீருடன் தீவிரமாக வினைபுரிந்து தீப்பிடிப்பதால் மண்ணெண்ணெயில் பாதுகாக்கப்படுகின்றன.",
            ),
            (
                "Which metal is the best conductor of electricity among all metals?",
                "அனைத்து உலோகங்களிலும் மின்சாரத்தை மிகச் சிறப்பாகக் கடத்தும் உலோகம் எது?",
                "Silver ($\\text{Ag}$)",
                "வெள்ளி ($\\text{Ag}$)",
                [
                    ("Copper ($\\text{Cu}$)", "தாமிரம் ($\\text{Cu}$)"),
                    ("Gold ($\\text{Au}$)", "தங்கம் ($\\text{Au}$)"),
                    ("Aluminium ($\\text{Al}$)", "அலுமினியம் ($\\text{Al}$)"),
                ],
                "Silver has the lowest electrical resistivity and highest electrical conductivity of any metal, followed by copper.",
                "வெள்ளி மிகக் குறைந்த மின்தடை எண்ணும் அதிக மின்கடத்துத்திறனும் கொண்ட உலோகமாகும்; அடுத்த இடத்தில் தாமிரம் உள்ளது.",
            ),
            (
                "Which oxide is amphoteric (reacts with both acids and bases)?",
                "அமிலம் மற்றும் காரம் ஆகிய இரண்டோடும் வினைபுரியும் ஈரியல்பு ஆக்சைடு (Amphoteric oxide) எது?",
                "Aluminium oxide ($\\text{Al}_2\\text{O}_3$) and Zinc oxide ($\\text{ZnO}$)",
                "அலுமினியம் ஆக்சைடு ($\\text{Al}_2\\text{O}_3$) மற்றும் துத்தநாக ஆக்சைடு ($\\text{ZnO}$)",
                [
                    ("Sodium oxide ($\\text{Na}_2\\text{O}$)", "சோடியம் ஆக்சைடு ($\\text{Na}_2\\text{O}$)"),
                    ("Carbon dioxide ($\\text{CO}_2$)", "கார்பன் டை ஆக்சைடு ($\\text{CO}_2$)"),
                    ("Sulphur dioxide ($\\text{SO}_2$)", "சல்பர் டை ஆக்சைடு ($\\text{SO}_2$)"),
                ],
                "Metal oxides like $\\text{Al}_2\\text{O}_3$ and $\\text{ZnO}$ exhibit both acidic and basic behaviour (amphoteric).",
                "$\\text{Al}_2\\text{O}_3$ மற்றும் $\\text{ZnO}$ ஆகியவை அமிலம் மற்றும் காரம் இரண்டோடும் வினைபுரிந்து உப்பும் நீரும் தருவதால் ஈரியல்பு ஆக்சைடுகள் எனப்படும்.",
            ),
            (
                "What is the chemical name of Slaked Lime?",
                "நீற்றிய சுண்ணாம்பின் (Slaked lime) வேதிப்பெயர் என்ன?",
                "Calcium hydroxide ($\\text{Ca(OH)}_2$)",
                "கால்சியம் ஹைட்ராக்சைடு ($\\text{Ca(OH)}_2$)",
                [
                    ("Calcium oxide ($\\text{CaO}$)", "கால்சியம் ஆக்சைடு ($\\text{CaO}$)"),
                    ("Calcium carbonate ($\\text{CaCO}_3$)", "கால்சியம் கார்பனேட் ($\\text{CaCO}_3$)"),
                    ("Calcium chloride ($\\text{CaCl}_2$)", "கால்சியம் குளோரைடு ($\\text{CaCl}_2$)"),
                ],
                "Quicklime is $\\text{CaO}$; adding water produces slaked lime $\\text{Ca(OH)}_2$ with evolution of heat.",
                "சுட்ட சுண்ணாம்பு $\\text{CaO}$; இதனுடன் நீர் சேர்க்கும்போது நீற்றிய சுண்ணாம்பு $\\text{Ca(OH)}_2$ கிடைக்கிறது.",
            ),
            (
                "Which compound is used in fire extinguishers along with sulphuric acid to release $\\text{CO}_2$?",
                "தீயணைப்பான்களில் கந்தக அமிலத்துடன் சேர்த்து $\\text{CO}_2$ வாயுவை உருவாக்கப் பயன்படும் சேர்மம் எது?",
                "Sodium bicarbonate ($\\text{NaHCO}_3$)",
                "சோடியம் பைகார்பனேட் ($\\text{NaHCO}_3$)",
                [
                    ("Sodium chloride ($\\text{NaCl}$)", "சோடியம் குளோரைடு ($\\text{NaCl}$)"),
                    ("Sodium hydroxide ($\\text{NaOH}$)", "சோடியம் ஹைட்ராக்சைடு ($\\text{NaOH}$)"),
                    ("Potassium nitrate ($\\text{KNO}_3$)", "பொட்டாசியம் நைட்ரேட் ($\\text{KNO}_3$)"),
                ],
                "In soda-acid fire extinguishers, $\\text{NaHCO}_3$ reacts with $\\text{H}_2\\text{SO}_4$ to release $\\text{CO}_2$, which cuts off oxygen supply.",
                "சோடா-அமிலத் தீயணைப்பானில் $\\text{NaHCO}_3$ உடன் $\\text{H}_2\\text{SO}_4$ வினைபுரிந்து $\\text{CO}_2$ வாயுவை வெளியிட்டு தீயை அணைக்கிறது.",
            ),
            (
                "What is the main constituent of Natural Gas and Biogas (Gobar gas)?",
                "இயற்கை எரிவாயு மற்றும் சாண எரிவாயுவின் (Biogas) முதன்மைக் கூறு எது?",
                "Methane ($\\text{CH}_4$)",
                "மீத்தேன் ($\\text{CH}_4$)",
                [
                    ("Butane ($\\text{C}_4\\text{H}_{10}$)", "பியூட்டேன் ($\\text{C}_4\\text{H}_{10}$)"),
                    ("Ethene ($\\text{C}_2\\text{H}_4$)", "ஈத்தீன் ($\\text{C}_2\\text{H}_4$)"),
                    ("Carbon monoxide ($\\text{CO}$)", "கார்பன் மோனாக்சைடு ($\\text{CO}$)"),
                ],
                "Biogas and CNG consist predominantly of methane ($\\text{CH}_4$), while LPG consists mainly of propane and butane.",
                "சாண எரிவாயு மற்றும் CNG-இன் முதன்மைக் கூறு மீத்தேன் ($\\text{CH}_4$); LPG-இன் முதன்மைக் கூறு புரோப்பேன் மற்றும் பியூட்டேன்.",
            ),
            (
                "Which substance is added to LPG cylinders to detect gas leakage by its strong smell?",
                "சமையல் எரிவாயு (LPG) கசிவைத் துர்நாற்றம் மூலம் கண்டறியச் சேர்க்கப்படும் வேதிப்பொருள் எது?",
                "Ethyl mercaptan ($\\text{C}_2\\text{H}_5\\text{SH}$)",
                "எத்தில் மெர்காப்டன் ($\\text{C}_2\\text{H}_5\\text{SH}$)",
                [
                    ("Methanol", "மெத்தனால்"),
                    ("Ammonia", "அம்மோனியா"),
                    ("Chloroform", "குளோரோஃபார்ம்"),
                ],
                "LPG is naturally odourless; a trace of foul-smelling ethyl mercaptan (ethanethiol) is added for safety detection.",
                "LPG மணமற்ற வாயு என்பதால் கசிவை உடனடியாக அறிய எத்தில் மெர்காப்டன் என்ற துர்நாற்றமுள்ள பொருள் சேர்க்கப்படுகிறது.",
            ),
            (
                "Which catalyst is used in the hydrogenation of vegetable oils to make vanaspati ghee?",
                "தாவர எண்ணெய்களை ஹைட்ரஜனேற்றம் செய்து வனஸ்பதி தயாரிக்கப் பயன்படும் வினையூக்கி எது?",
                "Nickel ($\\text{Ni}$)",
                "நிக்கல் ($\\text{Ni}$)",
                [
                    ("Iron ($\\text{Fe}$)", "இரும்பு ($\\text{Fe}$)"),
                    ("Vanadium pentoxide ($\\text{V}_2\\text{O}_5$)", "வெனடியம் பென்டாக்சைடு"),
                    ("Manganese dioxide ($\\text{MnO}_2$)", "மாங்கனீசு டை ஆக்சைடு"),
                ],
                "Unsaturated vegetable oils react with $\\text{H}_2$ in the presence of finely divided nickel catalyst to form saturated fats.",
                "நிறைவுறா தாவர எண்ணெய்களை நிக்கல் வினையூக்கி முன்னிலையில் ஹைட்ரஜனேற்றம் செய்யும்போது நிறைவுற்ற கொழுப்பு கிடைக்கிறது.",
            ),
            (
                "In Haber's process for the industrial manufacture of ammonia ($\\text{NH}_3$), which catalyst is used?",
                "அம்மோனியா ($\\text{NH}_3$) தயாரிக்கும் ஹேபர் முறையில் பயன்படும் வினையூக்கி எது?",
                "Finely divided Iron (with Molybdenum promoter)",
                "தூளாக்கப்பட்ட இரும்பு (மாலிப்டினம் ஊக்கியுடன்)",
                [
                    ("Nickel", "நிக்கல்"),
                    ("Copper", "தாமிரம்"),
                    ("Zinc oxide", "துத்தநாக ஆக்சைடு"),
                ],
                "Haber's process: $\\text{N}_2 + 3\\text{H}_2 \\rightleftharpoons 2\\text{NH}_3$ uses iron catalyst and molybdenum promoter at high pressure.",
                "ஹேபர் முறையில் இரும்பு வினையூக்கியாகவும் மாலிப்டினம் வினையூக்கி ஊக்கியாகவும் செயல்பட்டு அம்மோனியா தயாரிக்கப்படுகிறது.",
            ),
            (
                "Vulcanization of natural rubber involves heating it with which element to improve elasticity and strength?",
                "இயற்கை ரப்பரின் மீட்சித்தன்மை மற்றும் வலிமையை அதிகரிக்க எந்தத் தனிமத்துடன் வெப்பப்படுத்தப்படுகிறது (வல்கனைசேஷன்)?",
                "Sulphur ($\\text{S}$)",
                "கந்தகம் ($\\text{S}$)",
                [
                    ("Phosphorus ($\\text{P}$)", "பாஸ்பரஸ் ($\\text{P}$)"),
                    ("Silicon ($\\text{Si}$)", "சிலிக்கான் ($\\text{Si}$)"),
                    ("Chlorine ($\\text{Cl}$)", "குளோரின் ($\\text{Cl}$)"),
                ],
                "Charles Goodyear discovered vulcanization: sulphur forms cross-links between rubber polymer chains, making it tough and elastic.",
                "இயற்கை ரப்பருடன் கந்தகத்தைச் சேர்த்து வெப்பப்படுத்தும்போது குறுக்குப் பிணைப்புகள் உருவாகி ரப்பர் வலிமையடைகிறது.",
            ),
            (
                "Which gas is primarily responsible for the depletion of the stratospheric ozone layer?",
                "வளிமண்டல ஓசோன் படலச் சிதைவிற்கு முதன்மைக் காரணமாக உள்ள வாயுக்கள் யாவை?",
                "Chlorofluorocarbons (CFCs)",
                "குளோரோஃபுளோரோ கார்பன்கள் (CFCs)",
                [
                    ("Carbon dioxide ($\\text{CO}_2$)", "கார்பன் டை ஆக்சைடு ($\\text{CO}_2$)"),
                    ("Nitrogen ($\\text{N}_2$)", "நைட்ரஜன் ($\\text{N}_2$)"),
                    ("Argon ($\\text{Ar}$)", "ஆர்கான் ($\\text{Ar}$)"),
                ],
                "UV radiation breaks CFCs to release chlorine free radicals that catalytically destroy ozone ($\\text{O}_3$) molecules.",
                "CFC வாயுக்களிலிருந்து வெளிப்படும் குளோரின் தனி உறுப்புகள் ஓசோன் ($\\text{O}_3$) படலத்தைச் சிதைக்கின்றன.",
            ),
            (
                "Acid rain is mainly caused by atmospheric pollution of which two gases?",
                "அமில மழைக்குக் காரணமாக அமைந்த இரு முக்கிய மாசு வாயுக்கள் யாவை?",
                "Sulphur dioxide ($\\text{SO}_2$) and Nitrogen oxides ($\\text{NO}_x$)",
                "சல்பர் டை ஆக்சைடு ($\\text{SO}_2$) மற்றும் நைட்ரஜன் ஆக்சைடுகள் ($\\text{NO}_x$)",
                [
                    ("Carbon monoxide and Methane", "கார்பன் மோனாக்சைடு மற்றும் மீத்தேன்"),
                    ("Hydrogen and Helium", "ஹைட்ரஜன் மற்றும் ஹீலியம்"),
                    ("Oxygen and Argon", "ஆக்ஸிஜன் மற்றும் ஆர்கான்"),
                ],
                "$\\text{SO}_2$ and $\\text{NO}_2$ dissolve in rainwater forming $\\text{H}_2\\text{SO}_4$ and $\\text{HNO}_3$, lowering rain pH below $5.6$.",
                "$\\text{SO}_2$ மற்றும் $\\text{NO}_2$ மழைநீரில் கரைந்து $\\text{H}_2\\text{SO}_4$ மற்றும் $\\text{HNO}_3$ அமிலங்களை உருவாக்கி அமில மழையை ஏற்படுத்துகின்றன.",
            ),
            (
                "Which element is used in the manufacture of safety matchbox striking surfaces?",
                "பாதுகாப்புத் தீப்பெட்டியின் பக்கவாட்டுப் பரப்பில் பூசப்படும் தனிமம் எது?",
                "Red phosphorus",
                "சிவப்பு பாஸ்பரஸ்",
                [
                    ("White phosphorus", "வெள்ளை பாஸ்பரஸ்"),
                    ("Sodium", "சோடியம்"),
                    ("Magnesium", "மெக்னீசியம்"),
                ],
                "Red phosphorus (non-toxic and less reactive than white phosphorus) mixed with powdered glass coats the striking strip.",
                "நச்சுத்தன்மையற்ற சிவப்பு பாஸ்பரஸ் மற்றும் கண்ணாடித் தூள் தீப்பெட்டியின் உராய்வுப் பரப்பில் பூசப்படுகிறது.",
            ),
            (
                "Which compound is known as 'Laughing Gas'?",
                "'சிரிப்பூட்டும் வாயு' (Laughing Gas) என்று அழைக்கப்படும் சேர்மம் எது?",
                "Nitrous oxide ($\\text{N}_2\\text{O}$)",
                "நைட்ரஸ் ஆக்சைடு ($\\text{N}_2\\text{O}$)",
                [
                    ("Nitric oxide ($\\text{NO}$)", "நைட்ரிக் ஆக்சைடு ($\\text{NO}$)"),
                    ("Nitrogen dioxide ($\\text{NO}_2$)", "நைட்ரஜன் டை ஆக்சைடு ($\\text{NO}_2$)"),
                    ("Ammonia ($\\text{NH}_3$)", "அம்மோனியா ($\\text{NH}_3$)"),
                ],
                "Nitrous oxide ($\\text{N}_2\\text{O}$) is used as a mild anaesthetic in dentistry and is popularly called laughing gas.",
                "நைட்ரஸ் ஆக்சைடு ($\\text{N}_2\\text{O}$) சிரிப்பூட்டும் வாயு எனப்படுகிறது; இது பல் மருத்துவத்தில் மயக்க மருந்தாகப் பயன்படுகிறது.",
            ),
            (
                "Solder, used for joining electrical wires, is an alloy of:",
                "மின் கம்பிகளைப் பற்றவைக்கப் பயன்படும் பற்றாசு (Solder) எந்த இரு உலோகங்களின் கலவை?",
                "Lead and Tin ($\\text{Pb} + \\text{Sn}$)",
                "ஈயம் மற்றும் வெள்ளீயம் ($\\text{Pb} + \\text{Sn}$)",
                [
                    ("Copper and Zinc", "தாமிரம் மற்றும் துத்தநாகம்"),
                    ("Copper and Tin", "தாமிரம் மற்றும் வெள்ளீயம்"),
                    ("Iron and Nickel", "இரும்பு மற்றும் நிக்கல்"),
                ],
                "Solder ($\\text{Pb} + \\text{Sn}$) has a low melting point, making it ideal for welding electrical circuits.",
                "ஈயம் மற்றும் வெள்ளீயம் சேர்ந்த பற்றாசு குறைந்த உருகுநிலை கொண்டதால் மின்சுற்றுகளைப் பற்றவைக்கப் பயன்படுகிறது.",
            ),
            (
                "What is the chemical formula of rust formed on iron in moist air?",
                "ஈரப்பதமான காற்றில் இரும்பின் மீது உருவாகும் துருவின் (Rust) வேதி வாய்ப்பாடு என்ன?",
                "$\\text{Fe}_2\\text{O}_3\\cdot x\\text{H}_2\\text{O}$",
                "$\\text{Fe}_2\\text{O}_3\\cdot x\\text{H}_2\\text{O}$",
                [
                    ("$\\text{FeO}$", "$\\text{FeO}$"),
                    ("$\\text{FeSO}_4$", "$\\text{FeSO}_4$"),
                    ("$\\text{FeCl}_3$", "$\\text{FeCl}_3$"),
                ],
                "Rust is hydrated ferric oxide ($\\text{Fe}_2\\text{O}_3\\cdot x\\text{H}_2\\text{O}$), formed by oxidation of iron in the presence of oxygen and water.",
                "துரு என்பது நீரேறிய ஃபெரிக் ஆக்சைடு ($\\text{Fe}_2\\text{O}_3\\cdot x\\text{H}_2\\text{O}$) ஆகும்.",
            ),
            (
                "Which gas is used for artificial ripening of fruits?",
                "பழங்களைச் செயற்கையாகப் பழுக்க வைக்கப் பயன்படும் வாயு எது?",
                "Ethylene ($\\text{C}_2\\text{H}_4$)",
                "எத்திலீன் ($\\text{C}_2\\text{H}_4$)",
                [
                    ("Methane ($\\text{CH}_4$)", "மீத்தேன் ($\\text{CH}_4$)"),
                    ("Propane ($\\text{C}_3\\text{H}_8$)", "புரோப்பேன் ($\\text{C}_3\\text{H}_8$)"),
                    ("Nitrogen ($\\text{N}_2$)", "நைட்ரஜன் ($\\text{N}_2$)"),
                ],
                "Ethylene ($\\text{C}_2\\text{H}_4$) is a natural gaseous plant hormone safely used for controlled fruit ripening.",
                "எத்திலீன் ($\\text{C}_2\\text{H}_4$) பழங்களைப் பழுக்க வைக்கும் தாவர ஹார்மோன் வாயுவாகும்.",
            ),
            (
                "What is the pH of pure distilled water at $25^\\circ\\text{C}$?",
                "$25^\\circ\\text{C}$ வெப்பநிலையில் தூய காய்ச்சி வடித்த நீரின் pH மதிப்பு என்ன?",
                "$7$",
                "$7$",
                [
                    ("$0$", "$0$"),
                    ("$1$", "$1$"),
                    ("$14$", "$14$"),
                ],
                "Pure water is neutral with $[\\text{H}^+] = [\\text{OH}^-] = 10^{-7}\\text{ M}$, so $\\text{pH} = 7$.",
                "தூய நீர் நடுநிலையானது; இதில் $[\\text{H}^+] = 10^{-7}\\text{ M}$ என்பதால் $\\text{pH} = 7$ ஆகும்.",
            ),
            (
                "Methyl orange indicator shows which colours in acidic and basic solutions respectively?",
                "மெத்தில் ஆரஞ்சு நிறங்காட்டி அமில மற்றும் காரக் கரைசல்களில் முறையே காட்டும் நிறங்கள் யாவை?",
                "Red (pink) in acid; Yellow in base",
                "அமிலத்தில் சிவப்பு (இளஞ்சிவப்பு); காரத்தில் மஞ்சள்",
                [
                    ("Yellow in acid; Red in base", "அமிலத்தில் மஞ்சள்; காரத்தில் சிவப்பு"),
                    ("Colourless in acid; Pink in base", "அமிலத்தில் நிறமற்றது; காரத்தில் இளஞ்சிவப்பு"),
                    ("Blue in acid; Red in base", "அமிலத்தில் நீலம்; காரத்தில் சிவப்பு"),
                ],
                "Methyl orange turns red/pink in acids ($\\text{pH} < 3.1$) and yellow in bases ($\\text{pH} > 4.4$).",
                "மெத்தில் ஆரஞ்சு அமிலத்தில் சிவப்பு/இளஞ்சிவப்பு நிறத்தையும், காரத்தில் மஞ்சள் நிறத்தையும் காட்டும்.",
            ),
            (
                "Which substance is called 'Milk of Magnesia' and is widely used as an antacid?",
                "'மெக்னீசியா பால்மம்' (Milk of Magnesia) என அழைக்கப்படும் அமில நீக்கி (Antacid) எது?",
                "Magnesium hydroxide ($\\text{Mg(OH)}_2$)",
                "மெக்னீசியம் ஹைட்ராக்சைடு ($\\text{Mg(OH)}_2$)",
                [
                    ("Magnesium oxide ($\\text{MgO}$)", "மெக்னீசியம் ஆக்சைடு ($\\text{MgO}$)"),
                    ("Magnesium sulphate ($\\text{MgSO}_4$)", "மெக்னீசியம் சல்பேட் ($\\text{MgSO}_4$)"),
                    ("Calcium hydroxide ($\\text{Ca(OH)}_2$)", "கால்சியம் ஹைட்ராக்சைடு ($\\text{Ca(OH)}_2$)"),
                ],
                "A suspension of $\\text{Mg(OH)}_2$ in water (pH $\\approx 10$) neutralizes excess stomach HCl safely.",
                "மெக்னீசியம் ஹைட்ராக்சைடு ($\\text{Mg(OH)}_2$) இரைப்பையின் அதிகப்படியான அமிலத்தை நடுநிலையாக்கும் அமில நீக்கியாகும்.",
            ),
            (
                "Which element is the most abundant element in the Earth's crust by mass?",
                "பூமியின் மேலோட்டில் நிறை அடிப்படையில் மிக அதிகமாகக் காணப்படும் தனிமம் எது?",
                "Oxygen ($\\approx 46.6\\%$)",
                "ஆக்ஸிஜன் ($\\approx 46.6\\%$)",
                [
                    ("Silicon", "சிலிக்கான்"),
                    ("Aluminium", "அலுமினியம்"),
                    ("Iron", "இரும்பு"),
                ],
                "Order of abundance in Earth's crust: Oxygen ($46.6\\%$) > Silicon ($27.7\\%$) > Aluminium ($8.1\\%$) > Iron ($5.0\\%$).",
                "பூமியின் மேலோட்டில் ஆக்ஸிஜன் ($46.6\\%$) முதலிடத்திலும், சிலிக்கான் இரண்டாமிடத்திலும், அலுமினியம் (மிக அதிக உலோகம்) மூன்றாமிடத்திலும் உள்ளன.",
            ),
            (
                "Which is the hardest naturally occurring substance known?",
                "இயற்கையில் கிடைக்கும் மிகக் கடினமான பொருள் எது?",
                "Diamond",
                "வைரம் (Diamond)",
                [
                    ("Graphite", "கிராஃபைட்"),
                    ("Quartz", "குவார்ட்ஸ்"),
                    ("Platinum", "பிளாட்டினம்"),
                ],
                "In diamond, each carbon atom is tetrahedrally bonded to four other carbons by strong covalent bonds, creating a rigid 3D lattice.",
                "வைரத்தில் ஒவ்வொரு கார்பன் அணுவும் 4 கார்பன் அணுக்களுடன் வலுவான சகப்பிணைப்பால் இணைந்துள்ளதால் அது மிகக் கடினமானது.",
            ),
        ],
    )

    # --- Chemistry Python-Computed Numericals (36 Qs) ---

    # 1. Number of Neutrons: N = A - Z (6 Qs)
    for name_en, name_ta, sym, z, a in [
        ("Sodium", "சோடியம்", "Na", 11, 23),
        ("Chlorine-37", "குளோரின்-37", "Cl", 17, 37),
        ("Potassium", "பொட்டாசியம்", "K", 19, 39),
        ("Uranium-235", "யுரேனியம்-235", "U", 92, 235),
        ("Phosphorus", "பாஸ்பரஸ்", "P", 15, 31),
        ("Aluminium", "அலுமினியம்", "Al", 13, 27),
    ]:
        n = a - z
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Atomic Structure",
                anticipated_tag="Samacheer Kalvi Class 9 Science - Ch. 11: Atomic Structure",
                q_en=f"How many neutrons are present in an atom of {name_en} ($^{{{a}}}_{{{z}}}\\text{{{sym}}}$)?",
                q_ta=f"{name_ta} ($^{{{a}}}_{{{z}}}\\text{{{sym}}}$) அணுவில் உள்ள நியூட்ரான்களின் எண்ணிக்கை எவ்வளவு?",
                correct_en=f"${n}$",
                correct_ta=f"${n}$",
                distractors=[
                    (f"${z}$", f"${z}$"),
                    (f"${a}$", f"${a}$"),
                    (f"${n + 2}$", f"${n + 2}$"),
                ],
                exp_en=f"Number of neutrons $N = A - Z = {a} - {z} = {n}$.",
                exp_ta=f"நியூட்ரான்களின் எண்ணிக்கை $N = A - Z = {a} - {z} = {n}$.",
            )
        )

    # 2. Molar Mass Calculations (8 Qs)
    molar_cases = [
        ("Water", "நீர்", "\\text{H}_2\\text{O}", 18, "2(1) + 16 = 18"),
        ("Carbon dioxide", "கார்பன் டை ஆக்சைடு", "\\text{CO}_2", 44, "12 + 2(16) = 44"),
        ("Sulphuric acid", "கந்தக அமிலம்", "\\text{H}_2\\text{SO}_4", 98, "2(1) + 32 + 4(16) = 98"),
        ("Calcium carbonate", "கால்சியம் கார்பனேட்", "\\text{CaCO}_3", 100, "40 + 12 + 3(16) = 100"),
        ("Sodium hydroxide", "சோடியம் ஹைட்ராக்சைடு", "\\text{NaOH}", 40, "23 + 16 + 1 = 40"),
        ("Ammonia", "அம்மோனியா", "\\text{NH}_3", 17, "14 + 3(1) = 17"),
        ("Methane", "மீத்தேன்", "\\text{CH}_4", 16, "12 + 4(1) = 16"),
        ("Glucose", "குளுக்கோஸ்", "\\text{C}_6\\text{H}_{12}\\text{O}_6", 180, "6(12) + 12(1) + 6(16) = 180"),
    ]
    for name_en, name_ta, formula, mm, breakdown in molar_cases:
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Atoms and Molecules",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 7: Atoms and Molecules",
                q_en=f"Calculate the gram molecular mass (molar mass) of {name_en} (${formula}$).",
                q_ta=f"{name_ta} (${formula}$)-இன் கிராம் மூலக்கூறு நிறையை (மோலார் நிறை) கணக்கிடுக.",
                correct_en=f"${mm}\\text{{ g/mol}}$",
                correct_ta=f"${mm}\\text{{ கி/மோல்}}$",
                distractors=[
                    (f"${mm + 16}\\text{{ g/mol}}$", f"${mm + 16}\\text{{ கி/மோல்}}$"),
                    (f"${max(2, mm - 12)}\\text{{ g/mol}}$", f"${max(2, mm - 12)}\\text{{ கி/மோல்}}$"),
                    (f"${mm // 2}\\text{{ g/mol}}$", f"${mm // 2}\\text{{ கி/மோல்}}$"),
                ],
                exp_en=f"Molar mass of ${formula} = {breakdown}\\text{{ g/mol}}$.",
                exp_ta=f"${formula}$-இன் மோலார் நிறை $= {breakdown}\\text{{ கி/மோல்}}$.",
            )
        )

    # 3. Number of Moles: n = mass / molar_mass (6 Qs)
    mole_cases = [
        ("water ($\\text{H}_2\\text{O}$, $M=18$)", "நீர் ($\\text{H}_2\\text{O}$, $M=18$)", 90, 18),
        ("$\\text{CO}_2$ ($M=44$)", "$\\text{CO}_2$ ($M=44$)", 88, 44),
        ("$\\text{CaCO}_3$ ($M=100$)", "$\\text{CaCO}_3$ ($M=100$)", 250, 100),
        ("$\\text{NaOH}$ ($M=40$)", "$\\text{NaOH}$ ($M=40$)", 120, 40),
        ("$\\text{H}_2\\text{SO}_4$ ($M=98$)", "$\\text{H}_2\\text{SO}_4$ ($M=98$)", 196, 98),
        ("$\\text{NH}_3$ ($M=17$)", "$\\text{NH}_3$ ($M=17$)", 68, 17),
    ]
    for sub_en, sub_ta, mass, mm in mole_cases:
        n = mass / mm
        n_str = f"{int(n)}" if n == int(n) else f"{n:.1f}"
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Atoms and Molecules",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 7: Atoms and Molecules",
                q_en=f"Calculate the number of moles present in ${mass}\\text{{ g}}$ of {sub_en}.",
                q_ta=f"${mass}\\text{{ கி}}$ {sub_ta}-இல் உள்ள மோல்களின் எண்ணிக்கையைக் கணக்கிடுக.",
                correct_en=f"${n_str}\\text{{ moles}}$",
                correct_ta=f"${n_str}\\text{{ மோல்கள்}}$",
                distractors=[
                    (f"${round(n * 2, 1)}\\text{{ moles}}$", f"${round(n * 2, 1)}\\text{{ மோல்கள்}}$"),
                    (f"${round(n / 2, 2)}\\text{{ moles}}$", f"${round(n / 2, 2)}\\text{{ மோல்கள்}}$"),
                    (f"${mass}\\text{{ moles}}$", f"${mass}\\text{{ மோல்கள்}}$"),
                ],
                exp_en=f"Number of moles $n = \\frac{{\\text{{Mass}}}}{{\\text{{Molar mass}}}} = \\frac{{{mass}}}{{{mm}}} = {n_str}\\text{{ moles}}$.",
                exp_ta=f"மோல்களின் எண்ணிக்கை $n = \\frac{{\\text{{நிறை}}}}{{\\text{{மோலார் நிறை}}}} = \\frac{{{mass}}}{{{mm}}} = {n_str}\\text{{ மோல்கள்}}$.",
            )
        )

    # 4. pH & pOH Calculations (8 Qs)
    for exp_val in [1, 2, 3, 4]:
        ph = exp_val
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Types of Chemical Reactions",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 10: Types of Chemical Reactions",
                q_en=f"What is the pH of a strong acid solution whose hydrogen ion concentration is $[\\text{{H}}^+] = 10^{{-{exp_val}}}\\text{{ M}}$?",
                q_ta=f"ஹைட்ரஜன் அயனிச் செறிவு $[\\text{{H}}^+] = 10^{{-{exp_val}}}\\text{{ M}}$ கொண்ட வலிமைமிகு அமிலக் கரைசலின் pH மதிப்பு என்ன?",
                correct_en=f"${ph}$",
                correct_ta=f"${ph}$",
                distractors=[
                    (f"${14 - ph}$", f"${14 - ph}$"),
                    (f"${ph + 5}$", f"${ph + 5}$"),
                    (f"${-ph}$", f"${-ph}$"),
                ],
                exp_en=f"$\\text{{pH}} = -\\log_{{10}}[\\text{{H}}^+] = -\\log_{{10}}(10^{{-{exp_val}}}) = {ph}$.",
                exp_ta=f"கரைசலின் pH மதிப்பு $= -\\log_{{10}}[\\text{{H}}^+] = -\\log_{{10}}(10^{{-{exp_val}}}) = {ph}$.",
            )
        )

    for poh in [2, 3, 4, 5]:
        ph = 14 - poh
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Types of Chemical Reactions",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 10: Types of Chemical Reactions",
                q_en=f"If an aqueous solution at $25^\\circ\\text{{C}}$ has $\\text{{pOH}} = {poh}$, what is its $\\text{{pH}}$?",
                q_ta=f"$25^\\circ\\text{{C}}$-இல் ஒரு நீர்க்கரைசலின் $\\text{{pOH}} = {poh}$ எனில், அதன் $\\text{{pH}}$ மதிப்பு என்ன?",
                correct_en=f"${ph}$",
                correct_ta=f"${ph}$",
                distractors=[
                    (f"${poh}$", f"${poh}$"),
                    (f"${7 + poh}$", f"${7 + poh}$"),
                    (f"${7 - poh}$", f"${7 - poh}$"),
                ],
                exp_en=f"Since $\\text{{pH}} + \\text{{pOH}} = 14$, we get $\\text{{pH}} = 14 - {poh} = {ph}$.",
                exp_ta=f"$\\text{{pH}} + \\text{{pOH}} = 14$ என்பதால் $\\text{{pH}} = 14 - {poh} = {ph}$.",
            )
        )

    # 5. Solutions: Mass Percentage & Molarity (8 Qs)
    for solute, solvent in [(20, 80), (25, 75), (15, 85), (40, 160)]:
        total = solute + solvent
        pct = (solute * 100) // total
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Solutions",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 9: Solutions",
                q_en=f"A solution is prepared by dissolving ${solute}\\text{{ g}}$ of salt in ${solvent}\\text{{ g}}$ of water. Calculate the mass percentage of the solute.",
                q_ta=f"${solute}\\text{{ கி}}$ உப்பை ${solvent}\\text{{ கி}}$ நீரில் கரைத்துத் தயாரிக்கப்பட்ட கரைசலில் கரைபொருளின் நிறை சதவீதம் என்ன?",
                correct_en=f"${pct}\\%$",
                correct_ta=f"${pct}\\%$",
                distractors=[
                    (f"${round(solute * 100 / solvent, 1)}\\%$", f"${round(solute * 100 / solvent, 1)}\\%$"),
                    (f"${100 - pct}\\%$", f"${100 - pct}\\%$"),
                    (f"${pct // 2}\\%$", f"${pct // 2}\\%$"),
                ],
                exp_en=f"Mass of solution $= {solute} + {solvent} = {total}\\text{{ g}}$. Mass $\\% = \\frac{{{solute}}}{{{total}}} \\times 100 = {pct}\\%$.",
                exp_ta=f"கரைசலின் மொத்த நிறை $= {solute} + {solvent} = {total}\\text{{ கி}}$. நிறை $\\% = \\frac{{{solute}}}{{{total}}} \\times 100 = {pct}\\%$.",
            )
        )

    for moles, vol in [(2, 4), (3, 2), (4, 2), (5, 2.5)]:
        molarity = moles / vol
        m_str = f"{int(molarity)}" if molarity == int(molarity) else f"{molarity:.1f}"
        qs.append(
            make_mcq(
                subject="Science",
                chapter="Solutions",
                anticipated_tag="Samacheer Kalvi Class 10 Science - Ch. 9: Solutions",
                q_en=f"Calculate the molarity of a solution containing ${moles}\\text{{ moles}}$ of solute dissolved in ${vol}\\text{{ L}}$ of solution.",
                q_ta=f"${vol}\\text{{ லிட்டர்}}$ கரைசலில் ${moles}\\text{{ மோல்கள்}}$ கரைபொருள் கரைந்துள்ள கரைசலின் மோலாரிட்டி (Molarity) என்ன?",
                correct_en=f"${m_str}\\text{{ M}}$",
                correct_ta=f"${m_str}\\text{{ M}}$",
                distractors=[
                    (f"${moles * vol}\\text{{ M}}$", f"${moles * vol}\\text{{ M}}$"),
                    (f"${round(molarity * 2, 1)}\\text{{ M}}$", f"${round(molarity * 2, 1)}\\text{{ M}}$"),
                    (f"${round(molarity / 2, 2)}\\text{{ M}}$", f"${round(molarity / 2, 2)}\\text{{ M}}$"),
                ],
                exp_en=f"Molarity $M = \\frac{{\\text{{moles of solute}}}}{{\\text{{volume in litres}}}} = \\frac{{{moles}}}{{{vol}}} = {m_str}\\text{{ M}}$.",
                exp_ta=f"மோலாரிட்டி $M = \\frac{{\\text{{மோல்கள்}}}}{{\\text{{கன அளவு (லிட்டரில்)}}}} = \\frac{{{moles}}}{{{vol}}} = {m_str}\\text{{ M}}$.",
            )
        )

    return qs


def _biology_part_a() -> list[dict]:
    qs: list[dict] = []

    # --- 1. Cell Biology & Tissues ---
    _add_batch(
        qs,
        "Cell Biology",
        "Samacheer Kalvi Class 7 Science - Ch. 4: Cell Biology",
        [
            (
                "Which cell organelle is known as the 'Powerhouse of the Cell'?",
                "எந்த செல் நுண்ணுறுப்பு 'செல்லின் ஆற்றல் மையம்' (Powerhouse of the Cell) என அழைக்கப்படுகிறது?",
                "Mitochondria",
                "மைட்டோகாண்ட்ரியா",
                [
                    ("Ribosome", "ரைபோசோம்"),
                    ("Golgi apparatus", "கோல்கை உறுப்பு"),
                    ("Lysosome", "லைசோசோம்"),
                ],
                "Mitochondria carry out aerobic cellular respiration and synthesize ATP, the energy currency of the cell.",
                "மைட்டோகாண்ட்ரியா காற்று சுவாசம் மூலம் ATP ஆற்றல் மூலக்கூறுகளை உற்பத்தி செய்வதால் செல்லின் ஆற்றல் மையம் எனப்படுகிறது.",
            ),
            (
                "Which organelle is called the 'Suicidal Bag' of the cell due to its digestive hydrolytic enzymes?",
                "செரிமான நொதிகளைக் கொண்டிருப்பதால் செல்லின் 'தற்கொலைப் பை' (Suicidal Bag) என அழைக்கப்படும் நுண்ணுறுப்பு எது?",
                "Lysosome",
                "லைசோசோம்",
                [
                    ("Vacuole", "நுண்குமிழ்"),
                    ("Centrosome", "சென்ட்ரோசோம்"),
                    ("Peroxisome", "பெராக்சிசோம்"),
                ],
                "Lysosomes contain hydrolytic enzymes that digest worn-out organelles and can burst to destroy damaged cells.",
                "லைசோசோம்கள் செரிமான நொதிகளைக் கொண்டுள்ளன; செல் சேதமடையும்போது அவை வெடித்து செல்லையே சிதைப்பதால் தற்கொலைப் பை எனப்படுகின்றன.",
            ),
            (
                "Which cell organelle is the primary site of protein synthesis?",
                "புரதச் சேர்க்கையின் (Protein synthesis) முதன்மை இடமாகச் செயல்படும் செல் நுண்ணுறுப்பு எது?",
                "Ribosome",
                "ரைபோசோம்",
                [
                    ("Smooth endoplasmic reticulum", "வழவழப்பான எண்டோபிளாச வலை"),
                    ("Lysosome", "லைசோசோம்"),
                    ("Chloroplast", "பசுங்கணிகம்"),
                ],
                "Ribosomes translate mRNA into polypeptide chains (proteins) and are called the 'protein factories of the cell'.",
                "ரைபோசோம்கள் mRNA தகவல்களைப் புரதங்களாக மாற்றுவதால் செல்லின் புரதத் தொழிற்சாலைகள் எனப்படுகின்றன.",
            ),
            (
                "What is the main function of the Golgi apparatus (Golgi bodies)?",
                "கோல்கை உறுப்பின் (Golgi apparatus) முக்கியப் பணி என்ன?",
                "Packaging, modification, and secretion of proteins and lipids",
                "புரதங்கள் மற்றும் கொழுப்புகளைப் பொதியிடல், மாற்றியமைத்தல் மற்றும் சுரத்தல்",
                [
                    ("Photosynthesis", "ஒளிச்சேர்க்கை"),
                    ("ATP synthesis via Krebs cycle", "கிரெப்ஸ் சுழற்சி மூலம் ATP உருவாக்கம்"),
                    ("DNA replication", "DNA இரட்டிப்பாதல்"),
                ],
                "The Golgi apparatus modifies, sorts, packages, and transports proteins/lipids and forms lysosomes.",
                "கோல்கை உறுப்பு புரதங்களைப் பொதியிட்டுக் கடத்துகிறது மற்றும் லைசோசோம்களை உருவாக்குகிறது.",
            ),
            (
                "Which two cell organelles possess their own circular DNA and 70S ribosomes?",
                "தமக்கெனத் தனித்த DNA மற்றும் 70S ரைபோசோம்களைக் கொண்டுள்ள இரு செல் நுண்ணுறுப்புகள் யாவை?",
                "Mitochondria and Chloroplasts",
                "மைட்டோகாண்ட்ரியா மற்றும் பசுங்கணிகங்கள்",
                [
                    ("Lysosomes and Vacuoles", "லைசோசோம்கள் மற்றும் நுண்குமிழ்கள்"),
                    ("Golgi bodies and Ribosomes", "கோல்கை உறுப்புகள் மற்றும் ரைபோசோம்கள்"),
                    ("Centrioles and Peroxisomes", "சென்ட்ரியோல்கள் மற்றும் பெராக்சிசோம்கள்"),
                ],
                "Mitochondria and chloroplasts are semi-autonomous organelles containing their own DNA and 70S ribosomes.",
                "மைட்டோகாண்ட்ரியா மற்றும் பசுங்கணிகங்கள் தமக்கெனத் தனித்த DNA மற்றும் ரைபோசோம்களைக் கொண்ட பாதி-தன்னாட்சி உறுப்புகள் ஆகும்.",
            ),
            (
                "Plant cell walls are primarily composed of which polysaccharide?",
                "தாவர செல் சுவர் முதன்மையாக எந்த பாலிசாக்கரைடால் ஆனது?",
                "Cellulose",
                "செல்லுலோஸ்",
                [
                    ("Chitin", "கைட்டின்"),
                    ("Peptidoglycan", "பெப்டிடோகிளைக்கான்"),
                    ("Glycogen", "கிளைக்கோஜன்"),
                ],
                "Plant cell walls are made of cellulose; fungal cell walls are made of chitin; bacterial cell walls have peptidoglycan.",
                "தாவர செல் சுவர் செல்லுலோஸாலும், பூஞ்சை செல் சுவர் கைட்டினாலும், பாக்டீரியா செல் சுவர் பெப்டிடோகிளைக்கானாலும் ஆனது.",
            ),
            (
                "Which type of cell division is called 'Reduction Division' because it halves the chromosome number to form gametes?",
                "குரோமோசோம் எண்ணிக்கையைப் பாதியாகக் குறைத்து இனச்செல்களை உருவாக்குவதால் 'குன்றல் பகுப்பு' (Reduction division) எனப்படுவது எது?",
                "Meiosis",
                "மியாசிஸ் (குன்றல் பகுப்பு)",
                [
                    ("Mitosis", "மைட்டாசிஸ்"),
                    ("Amitosis", "ஏமைட்டாசிஸ்"),
                    ("Binary fission", "இருசமப்பிளவு"),
                ],
                "Meiosis reduces diploid ($2n$) germ cells into four haploid ($n$) gametes and introduces variation through crossing over.",
                "மியாசிஸ் இருமய ($2n$) செல்களை நான்கு ஒருமய ($n$) இனச்செல்களாகப் பிரித்து குரோமோசோம் எண்ணிக்கையைப் பாதியாக்குகிறது.",
            ),
            (
                "In which phase of mitosis do chromosomes align neatly along the equatorial (metaphase) plate?",
                "மைட்டாசிஸ் செல் பகுப்பின் எந்த நிலையில் குரோமோசோம்கள் செல்லின் மையத்தட்டில் (Equatorial plate) வரிசையாக அமையும்?",
                "Metaphase",
                "மெட்டாநிலை (Metaphase)",
                [
                    ("Prophase", "புரோநிலை"),
                    ("Anaphase", "அனாநிலை"),
                    ("Telophase", "டீலோநிலை"),
                ],
                "During metaphase, chromosomes condense maximally and align at the cell's equatorial plate attached to spindle fibres.",
                "மெட்டாநிலையில் குரோமோசோம்கள் கதிர்கோல் இழைகளுடன் இணைந்து செல்லின் மையத்தட்டில் வரிசையாக அமைகின்றன.",
            ),
            (
                "Who coined the term 'Cell' in 1665 after observing thin slices of cork?",
                "1665-இல் தக்கைத் துண்டுகளை நுண்ணோக்கியில் பார்த்து 'செல்' (Cell) என்ற சொல்லை முதலில் உருவாக்கியவர் யார்?",
                "Robert Hooke",
                "ராபர்ட் ஹூக்",
                [
                    ("Antonie van Leeuwenhoek", "ஆன்டன் வான் லூவன்ஹாக்"),
                    ("Robert Brown", "ராபர்ட் பிரவுன்"),
                    ("Matthias Schleiden", "மத்தியாஸ் ஷ்லீடன்"),
                ],
                "Robert Hooke observed dead cork cells in 1665; Leeuwenhoek first observed living cells; Robert Brown discovered the nucleus.",
                "ராபர்ட் ஹூக் 1665-இல் செல்லைக் கண்டறிந்தார்; லூவன்ஹாக் உயிருள்ள செல்லைப் பார்த்தார்; ராபர்ட் பிரவுன் உட்கருவைக் கண்டறிந்தார்.",
            ),
            (
                "Which plant tissue is responsible for mechanical strength and has heavily lignified dead cells (e.g., coconut husk)?",
                "லிக்னின் படிந்த இறந்த செல்களைக் கொண்டு தாவரத்திற்கு உறுதித்தன்மை அளிக்கும் திசு (எ.கா., தேங்காய் நார்) எது?",
                "Sclerenchyma",
                "ஸ்கிளிரன்கைமா (Sclerenchyma)",
                [
                    ("Parenchyma", "பாரன்கைமா"),
                    ("Collenchyma", "கோலன்கைமா"),
                    ("Aerenchyma", "ஏரன்கைமா"),
                ],
                "Sclerenchyma consists of thick-walled lignified dead cells (fibres and sclereids) providing rigid mechanical support.",
                "ஸ்கிளிரன்கைமா லிக்னின் படிந்த தடித்த சுவர் கொண்ட இறந்த செல்களால் ஆனது; இது தாவரத்திற்கு உறுதித்தன்மையைத் தருகிறது.",
            ),
        ],
    )

    # --- 2. Plant Anatomy, Physiology & Phytohormones ---
    _add_batch(
        qs,
        "Plant Anatomy and Plant Physiology",
        "Samacheer Kalvi Class 10 Science - Ch. 12: Plant Anatomy and Plant Physiology",
        [
            (
                "Which vascular tissue transports water and dissolved minerals from roots to leaves in plants?",
                "தாவரங்களில் வேர்களிலிருந்து இலைகளுக்கு நீரையும் கனிம உப்புகளையும் கடத்தும் வாஸ்குலார் திசு எது?",
                "Xylem",
                "சைலம் (Xylem)",
                [
                    ("Phloem", "ஃபுளோயம்"),
                    ("Cambium", "கேம்பியம்"),
                    ("Epidermis", "புறத்தோல்"),
                ],
                "Xylem conducts water and minerals unidirectionally upward; phloem translocates prepared food bidirectionally.",
                "சைலம் நீரையும் கனிமங்களையும் மேல்நோக்கிக் கடத்துகிறது; ஃபுளோயம் உணவை அனைத்துப் பகுதிகளுக்கும் கடத்துகிறது.",
            ),
            (
                "Which vascular tissue conducts synthesized food (sucrose) from leaves to all parts of the plant?",
                "இலைகளில் தயாரிக்கப்பட்ட உணவை (சுக்ரோஸ்) தாவரத்தின் பிற பகுதிகளுக்குக் கடத்தும் திசு எது?",
                "Phloem",
                "ஃபுளோயம் (Phloem)",
                [
                    ("Xylem", "சைலம்"),
                    ("Cortex", "புறணி"),
                    ("Pith", "பித்"),
                ],
                "Phloem sieve tubes and companion cells translocate organic nutrients from source (leaves) to sinks (roots, fruits, growing tips).",
                "ஃபுளோயத்தின் சல்லடைக் குழாய்கள் மற்றும் துணைச் செல்கள் உணவை இலைகளிலிருந்து பிற பகுதிகளுக்குக் கடத்துகின்றன.",
            ),
            (
                "In photosynthesis ($6\\text{CO}_2 + 12\\text{H}_2\\text{O} \\xrightarrow{\\text{light}} \\text{C}_6\\text{H}_{12}\\text{O}_6 + 6\\text{O}_2 + 6\\text{H}_2\\text{O}$), the oxygen released comes from:",
                "ஒளிச்சேர்க்கையின்போது வெளிப்படும் ஆக்ஸிஜன் ($\\text{O}_2$) எந்த மூலக்கூறின் பிளவால் கிடைக்கிறது?",
                "Photolysis of water ($\\text{H}_2\\text{O}$)",
                "நீரின் ஒளிப்பிளவு ($\\text{H}_2\\text{O}$)",
                [
                    ("Carbon dioxide ($\\text{CO}_2$)", "கார்பன் டை ஆக்சைடு ($\\text{CO}_2$)"),
                    ("Chlorophyll", "பச்சையம்"),
                    ("Glucose", "குளுக்கோஸ்"),
                ],
                "During the light reaction in thylakoid grana, photolysis splits water molecules to release $\\text{O}_2$, protons, and electrons.",
                "ஒளி வினையின்போது நீர் மூலக்கூறுகள் ஒளிப்பிளவு அடைவதால் ஆக்ஸிஜன் வாயு வெளியிடப்படுகிறது.",
            ),
            (
                "Where do the light reaction and dark reaction (Calvin cycle) of photosynthesis occur inside a chloroplast respectively?",
                "பசுங்கணிகத்தில் ஒளி வினை மற்றும் இருள் வினை (கால்வின் சுழற்சி) முறையே எங்கு நடைபெறுகின்றன?",
                "Grana (thylakoids) and Stroma",
                "கிரானா (தைலகாய்டு) மற்றும் ஸ்ட்ரோமா",
                [
                    ("Stroma and Grana", "ஸ்ட்ரோமா மற்றும் கிரானா"),
                    ("Matrix and Cristae", "மேட்ரிக்ஸ் மற்றும் கிரிஸ்டே"),
                    ("Cytoplasm and Nucleus", "சைட்டோபிளாசம் மற்றும் உட்கரு"),
                ],
                "Light-dependent reactions take place on thylakoid membranes (grana), while the Calvin cycle (dark reaction) occurs in the stroma.",
                "ஒளி வினை கிரானாவிலும் (தைலகாய்டு), இருள் வினை (கால்வின் சுழற்சி) ஸ்ட்ரோமாவிலும் நடைபெறுகின்றன.",
            ),
            (
                "Which central metal atom is present in the chlorophyll molecule?",
                "பச்சையம் (Chlorophyll) மூலக்கூறின் மையத்தில் உள்ள உலோக அணு எது?",
                "Magnesium ($\\text{Mg}$)",
                "மெக்னீசியம் ($\\text{Mg}$)",
                [
                    ("Iron ($\\text{Fe}$)", "இரும்பு ($\\text{Fe}$)"),
                    ("Calcium ($\\text{Ca}$)", "கால்சியம் ($\\text{Ca}$)"),
                    ("Copper ($\\text{Cu}$)", "தாமிரம் ($\\text{Cu}$)"),
                ],
                "Chlorophyll has a central $\\text{Mg}^{2+}$ ion in its porphyrin ring, whereas haemoglobin has $\\text{Fe}^{2+}$.",
                "பச்சையத்தின் மையத்தில் மெக்னீசியம் ($\\text{Mg}$) அணுவும், ஹீமோகுளோபினின் மையத்தில் இரும்பு ($\\text{Fe}$) அணுவும் உள்ளன.",
            ),
            (
                "The loss of water in the form of vapour from aerial parts of plants through stomata is called:",
                "தாவரங்களின் இலைத்துளைகள் வழியாக நீர் ஆவியாக வெளியேறும் நிகழ்வு எவ்வாறு அழைக்கப்படுகிறது?",
                "Transpiration",
                "நீராவிப்போக்கு (Transpiration)",
                [
                    ("Guttation", "நீர்க்கசிவு"),
                    ("Translocation", "இடம்பெயர்தல்"),
                    ("Imbibition", "உள்ளீர்த்தல்"),
                ],
                "Stomatal transpiration cools the plant and creates the transpirational pull that draws water up through xylem.",
                "இலைத்துளைகள் வழியாக நீர் ஆவியாவது நீராவிப்போக்கு எனப்படும்; இது நீரை மேல்நோக்கி இழுக்க உதவுகிறது.",
            ),
            (
                "Which plant hormone promotes cell elongation, apical dominance, and phototropism?",
                "செல் நீட்சி, நுனி ஆதிக்கம் மற்றும் ஒளிச்சார்பசைவைத் தூண்டும் தாவர ஹார்மோன் எது?",
                "Auxin (e.g., IAA)",
                "ஆக்ஸின் (எ.கா., IAA)",
                [
                    ("Abscisic acid (ABA)", "அப்சிசிக் அமிலம் (ABA)"),
                    ("Ethylene", "எத்திலீன்"),
                    ("Cytokinin", "சைட்டோகைனின்"),
                ],
                "Auxins (discovered by Went) accumulate on the shaded side of shoots, causing bending toward light and maintaining apical dominance.",
                "ஆக்ஸின்கள் தண்டின் நிழல் பகுதியில் சேர்ந்து செல் நீட்சியைத் தூண்டுகின்றன மற்றும் நுனி ஆதிக்கத்தை ஏற்படுத்துகின்றன.",
            ),
            (
                "Which phytohormone causes extraordinary stem elongation (bolting) and breaks seed dormancy?",
                "தண்டின் கணுவிடைப் பகுதி நீட்சியையும் (Bolting) விதை உறக்கத்தை நீக்குவதையும் தூண்டும் தாவர ஹார்மோன் எது?",
                "Gibberellin",
                "ஜிப்ரல்லின் (Gibberellin)",
                [
                    ("Abscisic acid", "அப்சிசிக் அமிலம்"),
                    ("Ethylene", "எத்திலீன்"),
                    ("Auxin", "ஆக்ஸின்"),
                ],
                "Gibberellins (originally discovered in *Gibberella fujikuroi* causing 'bakanae' disease in rice) stimulate internode elongation and seed germination.",
                "ஜிப்ரல்லின்கள் நெற்பயிரில் கோமாளித்தன நோயை உண்டாக்கிய பூஞ்சையிலிருந்து கண்டறியப்பட்டன; இவை தண்டு நீட்சி மற்றும் விதை முளைத்தலைத் தூண்டும்.",
            ),
            (
                "Which plant hormone promotes cell division (cytokinesis) and delays leaf senescence (Richmond-Lang effect)?",
                "செல் பகுப்பைத் (Cytokinesis) தூண்டி இலைகள் முதுமையடைவதைத் தாமதப்படுத்தும் தாவர ஹார்மோன் எது?",
                "Cytokinin",
                "சைட்டோகைனின் (Cytokinin)",
                [
                    ("Abscisic acid", "அப்சிசிக் அமிலம்"),
                    ("Ethylene", "எத்திலீன்"),
                    ("Gibberellin", "ஜிப்ரல்லின்"),
                ],
                "Cytokinins (e.g., zeatin in coconut milk) stimulate rapid cell division and delay yellowing/aging of leaves.",
                "சைட்டோகைனின்கள் (எ.கா., இளநீரில் உள்ள சியாட்டின்) செல் பகுப்பைத் தூண்டி இலைகள் முதுமையடைவதைத் தாமதப்படுத்துகின்றன.",
            ),
            (
                "Which plant hormone is called the 'Stress Hormone' because it closes stomata during drought and induces dormancy?",
                "வறட்சியின்போது இலைத்துளைகளை மூடச் செய்து தாவரத்தைப் பாதுகாப்பதால் 'இறுக்க நிலை ஹார்மோன்' (Stress hormone) எனப்படுவது எது?",
                "Abscisic acid (ABA)",
                "அப்சிசிக் அமிலம் (ABA)",
                [
                    ("Auxin", "ஆக்ஸின்"),
                    ("Cytokinin", "சைட்டோகைனின்"),
                    ("Gibberellin", "ஜிப்ரல்லின்"),
                ],
                "Abscisic acid (ABA) is a growth inhibitor that promotes stomatal closure under water stress and promotes abscission and dormancy.",
                "அப்சிசிக் அமிலம் (ABA) வளர்ச்சி அடக்கி ஹார்மோன்; வறட்சியின்போது இலைத்துளைகளை மூடச் செய்வதால் இறுக்க நிலை ஹார்மோன் எனப்படுகிறது.",
            ),
            (
                "In aerobic respiration, the complete oxidation of one molecule of glucose yields how many ATP molecules approximately?",
                "காற்று சுவாசத்தில் ஒரு மூலக்கூறு குளுக்கோஸ் முழுமையாக ஆக்ஸிஜனேற்றம் அடையும்போது சுமார் எத்தனை ATP மூலக்கூறுகள் உருவாகின்றன?",
                "$36$ to $38\\text{ ATP}$",
                "$36$ முதல் $38\\text{ ATP}$",
                [
                    ("$2\\text{ ATP}$", "$2\\text{ ATP}$"),
                    ("$8\\text{ ATP}$", "$8\\text{ ATP}$"),
                    ("$100\\text{ ATP}$", "$100\\text{ ATP}$"),
                ],
                "Aerobic respiration (glycolysis + Krebs cycle + electron transport chain) yields 36–38 ATP, whereas anaerobic respiration yields only 2 ATP.",
                "காற்று சுவாசத்தில் 36–38 ATP மூலக்கூறுகளும், காற்றில்லா சுவாசத்தில் 2 ATP மூலக்கூறுகளும் மட்டுமே உருவாகின்றன.",
            ),
        ],
    )

    # --- 3. Human Organ Systems (Digestion, Circulation, Excretion, Nervous, Endocrine) ---
    _add_batch(
        qs,
        "Organ Systems in Animals",
        "Samacheer Kalvi Class 9 Science - Ch. 20: Organ Systems in Animals",
        [
            (
                "Which enzyme present in human saliva begins the digestion of starch into maltose?",
                "மனித உமிழ்நீரில் காணப்பட்டு ஸ்டார்ச்சை மால்டோஸாகச் செரிக்கத் தொடங்கும் நொதி எது?",
                "Salivary amylase (Ptyalin)",
                "உமிழ்நீர் அமைலேஸ் (டையலின்)",
                [
                    ("Pepsin", "பெப்சின்"),
                    ("Trypsin", "டிரிப்சின்"),
                    ("Lipase", "லைபேஸ்"),
                ],
                "Salivary amylase (ptyalin) acts in slightly alkaline/neutral mouth pH to hydrolyze starch into maltose.",
                "உமிழ்நீர் அமைலேஸ் (டையலின்) வாயிலேயே ஸ்டார்ச்சை மால்டோஸாக மாற்றத் தொடங்குகிறது.",
            ),
            (
                "Which enzyme in gastric juice digests proteins into peptones in the acidic medium of the stomach?",
                "இரைப்பையின் அமில ஊடகத்தில் புரதங்களை பெப்டோன்களாகச் செரிக்கும் நொதி எது?",
                "Pepsin",
                "பெப்சின் (Pepsin)",
                [
                    ("Amylase", "அமைலேஸ்"),
                    ("Lipase", "லைபேஸ்"),
                    ("Maltase", "மால்டேஸ்"),
                ],
                "Stomach HCl activates pepsinogen into pepsin, which initiates protein digestion.",
                "இரைப்பையில் உள்ள HCl பெப்சினோஜனை பெப்சினாக மாற்றி புரதச் செரிமானத்தைத் தொடங்குகிறது.",
            ),
            (
                "Bile juice, which emulsifies fats, is produced by the _____ and stored in the _____.",
                "கொழுப்புகளைப் பால்மமாக்கும் பித்தநீர் _____ -இல் உற்பத்தியாகி _____ -இல் சேமிக்கப்படுகிறது.",
                "Liver; Gall bladder",
                "கல்லீரல்; பித்தப்பை",
                [
                    ("Pancreas; Stomach", "கணையம்; இரைப்பை"),
                    ("Gall bladder; Liver", "பித்தப்பை; கல்லீரல்"),
                    ("Spleen; Kidney", "மண்ணீரல்; சிறுநீரகம்"),
                ],
                "Bile is synthesized by liver hepatocytes, stored/concentrated in the gall bladder, and contains no digestive enzymes—only bile salts for fat emulsification.",
                "பித்தநீர் கல்லீரலில் உற்பத்தியாகி பித்தப்பையில் சேமிக்கப்படுகிறது; இதில் நொதிகள் இல்லை, ஆனால் பித்த உப்புகள் கொழுப்பைப் பால்மமாக்குகின்றன.",
            ),
            (
                "Which blood group is called the 'Universal Donor' and which is the 'Universal Recipient' respectively?",
                "'அனைவருக்கும் இரத்தம் கொடுப்போர்' மற்றும் 'அனைவரிடமும் இரத்தம் பெறுவோர்' ஆகிய இரத்த வகைகள் முறையே யாவை?",
                "O negative (O) and AB positive (AB)",
                "O வகை மற்றும் AB வகை",
                [
                    ("AB and O", "AB மற்றும் O"),
                    ("A and B", "A மற்றும் B"),
                    ("B and O", "B மற்றும் O"),
                ],
                "Type O RBCs lack A and B antigens (universal donor); type AB plasma lacks anti-A and anti-B antibodies (universal recipient).",
                "O வகை இரத்தத்தில் A, B ஆன்டிஜன்கள் இல்லாததால் அனைவருக்கும் கொடுக்கலாம்; AB வகையில் ஆன்டிபாடிகள் இல்லாததால் அனைவரிடமும் பெறலாம்.",
            ),
            (
                "How many chambers does the human heart have?",
                "மனித இதயத்தில் எத்தனை அறைகள் (Chambers) உள்ளன?",
                "$4$ (2 atria and 2 ventricles)",
                "$4$ (2 ஆரிக்கிள்கள் மற்றும் 2 வென்ட்ரிக்கிள்கள்)",
                [
                    ("$2$ (1 atrium and 1 ventricle)", "$2$ (1 ஆரிக்கிள் மற்றும் 1 வென்ட்ரிக்கிள்)"),
                    ("$3$ (2 atria and 1 ventricle)", "$3$ (2 ஆரிக்கிள்கள் மற்றும் 1 வென்ட்ரிக்கிள்)"),
                    ("$5$", "$5$"),
                ],
                "Mammals and birds have a 4-chambered heart enabling complete double circulation; fish have 2, amphibians/most reptiles have 3.",
                "மனிதன் மற்றும் பறவைகளுக்கு 4 அறைகள், மீன்களுக்கு 2 அறைகள், இருவாழ்விகள் மற்றும் பெரும்பாலான ஊர்வனவற்றிற்கு 3 அறைகள் உள்ளன.",
            ),
            (
                "Which node in the right atrium acts as the natural 'Pacemaker' of the human heart?",
                "வலது ஆரிக்கிளில் அமைந்து மனித இதயத்தின் இயற்கை 'பேஸ்மேக்கர்' (Pacemaker) என அழைக்கப்படும் முடிச்சு எது?",
                "Sino-Atrial (SA) node",
                "சைனோ-ஆரிக்குலார் (SA) முடிச்சு",
                [
                    ("Atrio-Ventricular (AV) node", "ஏட்ரியோ-வென்ட்ரிக்குலார் (AV) முடிச்சு"),
                    ("Bundle of His", "ஹிஸ் கற்றை"),
                    ("Purkinje fibres", "பர்கின்ஜி இழைகள்"),
                ],
                "The SA node spontaneously initiates rhythmic electrical impulses that set the heartbeat rate (~72 beats/min).",
                "SA முடிச்சு தானாகவே மின்துடிப்புகளை உருவாக்கி இதயத் துடிப்பைத் தொடங்குவதால் இதயத்தின் பேஸ்மேக்கர் எனப்படுகிறது.",
            ),
            (
                "What is the normal blood pressure of a healthy adult human?",
                "ஆரோக்கியமான மனிதனின் இயல்பான இரத்த அழுத்தம் (Blood pressure) எவ்வளவு?",
                "$120 / 80\\text{ mm Hg}$",
                "$120 / 80\\text{ மி.மீ பாதரசம் (mm Hg)}$",
                [
                    ("$80 / 120\\text{ mm Hg}$", "$80 / 120\\text{ mm Hg}$"),
                    ("$140 / 90\\text{ mm Hg}$", "$140 / 90\\text{ mm Hg}$"),
                    ("$100 / 60\\text{ mm Hg}$", "$100 / 60\\text{ mm Hg}$"),
                ],
                "Normal systolic pressure is $120\\text{ mm Hg}$ and diastolic pressure is $80\\text{ mm Hg}$, measured by a sphygmomanometer.",
                "இயல்பான சிஸ்டோலிக் அழுத்தம் $120\\text{ mm Hg}$ மற்றும் டயஸ்டோலிக் அழுத்தம் $80\\text{ mm Hg}$; இதனை ஸ்பிக்மோமானோமீட்டர் அளவிடுகிறது.",
            ),
            (
                "Which blood vessel carries deoxygenated blood from the right ventricle to the lungs?",
                "வலது வென்ட்ரிக்கிளிலிருந்து ஆக்ஸிஜனற்ற இரத்தத்தை நுரையீரலுக்கு எடுத்துச் செல்லும் இரத்தக் குழாய் எது?",
                "Pulmonary artery",
                "நுரையீரல் தமனி (Pulmonary artery)",
                [
                    ("Pulmonary vein", "நுரையீரல் சிரை"),
                    ("Aorta", "மகாதமனி"),
                    ("Vena cava", "பெருஞ்சிரை"),
                ],
                "Pulmonary artery is the only artery carrying deoxygenated blood; pulmonary vein is the only vein carrying oxygenated blood.",
                "நுரையீரல் தமனி மட்டுமே ஆக்ஸிஜனற்ற இரத்தத்தைக் கடத்தும் தமனியாகும்; நுரையீரல் சிரை ஆக்ஸிஜன் நிறைந்த இரத்தத்தைக் கடத்தும்.",
            ),
            (
                "What is the structural and functional unit of the human kidney?",
                "மனித சிறுநீரகத்தின் அமைப்பு மற்றும் செயல் அலகு எது?",
                "Nephron",
                "நெஃப்ரான் (Nephron)",
                [
                    ("Neuron", "நியூரான்"),
                    ("Alveolus", "காற்று நுண்ணறை"),
                    ("Sarcomere", "சார்க்கோமியர்"),
                ],
                "Each human kidney contains about 1 million nephrons that filter blood (glomerular filtration), reabsorb nutrients, and form urine.",
                "ஒவ்வொரு சிறுநீரகத்திலும் சுமார் 10 லட்சம் நெஃப்ரான்கள் இரத்தத்தை வடிகட்டி சிறுநீரை உருவாக்குகின்றன.",
            ),
            (
                "Which part of the human brain is responsible for maintaining body posture, balance, and muscular coordination?",
                "உடல் சமநிலை, தோரணை மற்றும் தசை இயக்க ஒருங்கிணைப்பைக் கட்டுப்படுத்தும் மூளையின் பகுதி எது?",
                "Cerebellum",
                "சிறுமூளை (Cerebellum)",
                [
                    ("Cerebrum", "பெருமூளை"),
                    ("Medulla oblongata", "முகுளம்"),
                    ("Hypothalamus", "ஹைப்போதாலமஸ்"),
                ],
                "The cerebellum coordinates voluntary muscle movements and equilibrium; the cerebrum handles intelligence/memory; medulla controls involuntary breathing/heart rate.",
                "சிறுமூளை உடல் சமநிலையையும் தசை ஒருங்கிணைப்பையும், பெருமூளை சிந்தனை மற்றும் நினைவாற்றலையும், முகுளம் சுவாசம் மற்றும் இதயத் துடிப்பையும் கட்டுப்படுத்துகின்றன.",
            ),
            (
                "Which part of the brain regulates body temperature, hunger, thirst, and acts as the link between nervous and endocrine systems?",
                "உடல் வெப்பநிலை, பசி, தாகம் ஆகியவற்றைக் கட்டுப்படுத்தி நரம்பு மற்றும் நாளமில்லாச் சுரப்பி மண்டலங்களை இணைக்கும் மூளைப் பகுதி எது?",
                "Hypothalamus",
                "ஹைப்போதாலமஸ் (Hypothalamus)",
                [
                    ("Pons", "பான்ஸ்"),
                    ("Cerebellum", "சிறுமூளை"),
                    ("Olfactory lobe", "நுகர்ச்சிப் பகுதி"),
                ],
                "The hypothalamus acts as the body's thermoregulatory centre and controls the pituitary gland.",
                "ஹைப்போதாலமஸ் உடல் வெப்பநிலையைக் கட்டுப்படுத்தும் மையமாகவும் பிட்யூட்டரி சுரப்பியைக் கட்டுப்படுத்தும் பகுதியாகவும் செயல்படுகிறது.",
            ),
            (
                "Which endocrine gland is called the 'Master Gland' because its hormones regulate other endocrine glands?",
                "பிற நாளமில்லாச் சுரப்பிகளைக் கட்டுப்படுத்தும் ஹார்மோன்களைச் சுரப்பதால் 'தலைமைச் சுரப்பி' (Master Gland) எனப்படுவது எது?",
                "Pituitary gland",
                "பிட்யூட்டரி சுரப்பி",
                [
                    ("Thyroid gland", "தைராய்டு சுரப்பி"),
                    ("Adrenal gland", "அட்ரினல் சுரப்பி"),
                    ("Pancreas", "கணையம்"),
                ],
                "The pituitary gland (hypophysis) at the base of the brain secretes tropic hormones (TSH, ACTH, FSH, LH) and growth hormone (GH).",
                "மூளையின் அடிப்பகுதியில் அமைந்துள்ள பிட்யூட்டரி சுரப்பி பிற சுரப்பிகளைக் கட்டுப்படுத்துவதால் தலைமைச் சுரப்பி எனப்படுகிறது.",
            ),
            (
                "Which hormone secreted by beta cells of the Islets of Langerhans in the pancreas lowers blood glucose levels?",
                "கணையத்தின் லாங்கர்ஹான் திட்டுகளில் உள்ள பீட்டா செல்களால் சுரக்கப்பட்டு இரத்த சர்க்கரை அளவைக் குறைக்கும் ஹார்மோன் எது?",
                "Insulin",
                "இன்சுலின் (Insulin)",
                [
                    ("Glucagon", "குளுக்கோகான்"),
                    ("Thyroxine", "தைராக்சின்"),
                    ("Adrenaline", "அட்ரினலின்"),
                ],
                "Insulin converts excess blood glucose into glycogen in liver/muscles; its deficiency causes Diabetes mellitus.",
                "இன்சுலின் இரத்த குளுக்கோஸை கிளைக்கோஜனாக மாற்றி சர்க்கரை அளவைக் குறைக்கிறது; இதன் குறைபாட்டால் நீரிழிவு நோய் (Diabetes mellitus) ஏற்படும்.",
            ),
            (
                "Which hormone is known as the 'Emergency Hormone' or 'Fight-or-Flight Hormone'?",
                "'அவசரகால ஹார்மோன்' (Emergency / Fight-or-Flight hormone) என அழைக்கப்படும் ஹார்மோன் எது?",
                "Adrenaline (Epinephrine)",
                "அட்ரினலின் (எபிநெஃப்ரின்)",
                [
                    ("Insulin", "இன்சுலின்"),
                    ("Melatonin", "மெலடோனின்"),
                    ("Oxytocin", "ஆக்ஸிடோசின்"),
                ],
                "Adrenaline, secreted by the adrenal medulla during stress or fear, increases heart rate, blood pressure, and blood glucose.",
                "அட்ரினல் மெடுல்லா சுரக்கும் அட்ரினலின் அச்சம் அல்லது அவசர நிலையில் இதயத் துடிப்பையும் ஆற்றலையும் அதிகரிக்கிறது.",
            ),
            (
                "Deficiency of Antidiuretic Hormone (ADH / Vasopressin) from the posterior pituitary causes which condition?",
                "பின்புற பிட்யூட்டரியிலிருந்து சுரக்கும் ஆன்டிடையூரிடிக் ஹார்மோன் (ADH / வாசோபிரசின்) குறைபாட்டால் ஏற்படும் நோய் எது?",
                "Diabetes insipidus (excessive dilute urine)",
                "டயாபடீஸ் இன்சிபிடஸ் (அதிகப்படியான நீர்த்த சிறுநீர் வெளியேற்றம்)",
                [
                    ("Diabetes mellitus", "டயாபடீஸ் மெல்லிடஸ்"),
                    ("Simple goitre", "எளிய காய்டர்"),
                    ("Acromegaly", "அக்ரோமெகலி"),
                ],
                "ADH promotes water reabsorption in kidney tubules; its lack leads to polyuria (excessive dilute urination) called diabetes insipidus.",
                "ADH சிறுநீரகத்தில் நீர் மீள உறிஞ்சப்படுவதைத் தூண்டும்; இதன் குறைபாட்டால் அதிக அளவு சிறுநீர் வெளியேறும் டயாபடீஸ் இன்சிபிடஸ் ஏற்படும்.",
            ),
            (
                "Which element is essential for the synthesis of Thyroxine hormone by the thyroid gland?",
                "தைராய்டு சுரப்பி தைராக்சின் ஹார்மோனை உற்பத்தி செய்ய அத்தியாவசியமான தனிமம் எது?",
                "Iodine",
                "அயோடின் (Iodine)",
                [
                    ("Iron", "இரும்பு"),
                    ("Sodium", "சோடியம்"),
                    ("Phosphorus", "பாஸ்பரஸ்"),
                ],
                "Iodine deficiency impairs thyroxine synthesis and causes enlargement of the thyroid gland (simple goitre).",
                "அயோடின் குறைபாட்டால் தைராக்சின் உற்பத்தி குறைந்து தைராய்டு சுரப்பி வீங்கும் எளிய காய்டர் நோய் ஏற்படுகிறது.",
            ),
            (
                "Which gland acts as both an exocrine gland (digestive enzymes) and an endocrine gland (hormones)?",
                "நாளமுள்ள சுரப்பியாகவும் (செரிமான நொதிகள்) நாளமில்லாச் சுரப்பியாகவும் (ஹார்மோன்கள்) செயல்படும் இருபணிச் சுரப்பி எது?",
                "Pancreas",
                "கணையம் (Pancreas)",
                [
                    ("Thyroid gland", "தைராய்டு சுரப்பி"),
                    ("Pituitary gland", "பிட்யூட்டரி சுரப்பி"),
                    ("Salivary gland", "உமிழ்நீர் சுரப்பி"),
                ],
                "The pancreas is a heterocrine (dual) gland: acini secrete pancreatic juice into the duodenum, while Islets of Langerhans secrete insulin and glucagon into blood.",
                "கணையம் செரிமான நொதிகளைச் சுரக்கும் நாளமுள்ள சுரப்பியாகவும், இன்சுலின்/குளுக்கோகான் சுரக்கும் நாளமில்லாச் சுரப்பியாகவும் செயல்படுகிறது.",
            ),
            (
                "Which hormone secreted by the pineal gland regulates the sleep-wake circadian rhythm?",
                "பீனியல் சுரப்பியால் சுரக்கப்பட்டு தூக்கம்-விழிப்பு சுழற்சியைக் (Circadian rhythm) கட்டுப்படுத்தும் ஹார்மோன் எது?",
                "Melatonin",
                "மெலடோனின் (Melatonin)",
                [
                    ("Calcitonin", "கால்சிடோனின்"),
                    ("Prolactin", "புரோலாக்டின்"),
                    ("Cortisol", "கார்டிசோல்"),
                ],
                "Melatonin is called the 'time messenger' because it signals darkness and regulates sleep-wake cycles.",
                "பீனியல் சுரப்பி சுரக்கும் மெலடோனின் 'காலத் தூதுவர்' எனப்படுகிறது; இது தூக்க சுழற்சியைக் கட்டுப்படுத்துகிறது.",
            ),
            (
                "What is the lifespan of human Red Blood Corpuscles (RBCs / Erythrocytes)?",
                "மனித இரத்த சிவப்பணுக்களின் (RBC) சராசரி வாழ்நாள் எவ்வளவு?",
                "$120\\text{ days}$",
                "$120\\text{ நாட்கள்}$",
                [
                    ("$10\\text{ days}$", "$10\\text{ நாட்கள்}$"),
                    ("$30\\text{ days}$", "$30\\text{ நாட்கள்}$"),
                    ("$365\\text{ days}$", "$365\\text{ நாட்கள்}$"),
                ],
                "Mature mammalian RBCs lack a nucleus, live about 120 days, and are destroyed in the spleen ('graveyard of RBCs').",
                "மனித இரத்த சிவப்பணுக்கள் சுமார் 120 நாட்கள் உயிர்வாழ்ந்து மண்ணீரலில் (சிவப்பணுக்களின் கல்லறை) அழிக்கப்படுகின்றன.",
            ),
            (
                "Which blood component is essential for blood clotting (coagulation) at a wound site?",
                "காயம் ஏற்பட்ட இடத்தில் இரத்தம் உறைவதற்கு (Blood clotting) உதவும் இரத்த அணு எது?",
                "Platelets (Thrombocytes)",
                "இரத்தத் தட்டுகள் (த்ரோம்போசைட்டுகள்)",
                [
                    ("Erythrocytes (RBC)", "இரத்த சிவப்பணுக்கள்"),
                    ("Lymphocytes", "லிம்போசைட்டுகள்"),
                    ("Eosinophils", "இயோசினோபில்கள்"),
                ],
                "Platelets release thromboplastin which, with $\\text{Ca}^{2+}$ and Vitamin K, converts prothrombin to thrombin and fibrinogen to fibrin clot.",
                "இரத்தத் தட்டுகள் த்ரோம்போபிளாஸ்டினை வெளியிட்டு $\\text{Ca}^{2+}$ மற்றும் வைட்டமின் K உதவியுடன் இரத்த உறைதலை நிகழ்த்துகின்றன.",
            ),
        ],
    )

    return qs


def _biology_part_b() -> list[dict]:
    qs: list[dict] = []

    # --- 4. Vitamins & Deficiency Diseases ---
    _add_batch(
        qs,
        "Health and Hygiene",
        "Samacheer Kalvi Class 6 Science - Ch. 5: Health and Hygiene",
        [
            (
                "Deficiency of Vitamin A (Retinol) causes which eye disorder?",
                "வைட்டமின் A (ரெட்டினால்) குறைபாட்டால் ஏற்படும் கண் நோய் எது?",
                "Night blindness (Nyctalopia) and Xerophthalmia",
                "மாலைக்கண் நோய் (Nyctalopia) மற்றும் ஜீரோப்தால்மியா",
                [
                    ("Scurvy", "ஸ்கர்வி"),
                    ("Rickets", "ரிக்கெட்ஸ்"),
                    ("Beriberi", "பெரிபெரி"),
                ],
                "Vitamin A (Retinol) is needed for rhodopsin pigment in retinal rods; its deficiency causes night blindness.",
                "விழித்திரையின் ரோடாப்சின் நிறமிக்கு வைட்டமின் A அவசியம்; இதன் குறைபாட்டால் மாலைக்கண் நோய் ஏற்படுகிறது.",
            ),
            (
                "Which vitamin deficiency causes Beriberi?",
                "எந்த வைட்டமின் குறைபாட்டால் 'பெரிபெரி' (Beriberi) நோய் ஏற்படுகிறது?",
                "Vitamin $\\text{B}_1$ (Thiamine)",
                "வைட்டமின் $\\text{B}_1$ (தயமின்)",
                [
                    ("Vitamin $\\text{B}_2$ (Riboflavin)", "வைட்டமின் $\\text{B}_2$ (ரிபோஃபிளேவின்)"),
                    ("Vitamin $\\text{B}_3$ (Niacin)", "வைட்டமின் $\\text{B}_3$ (நியாசின்)"),
                    ("Vitamin $\\text{B}_{12}$ (Cyanocobalamin)", "வைட்டமின் $\\text{B}_{12}$ (சயனோகோபாலமின்)"),
                ],
                "Thiamine (Vitamin $\\text{B}_1$) deficiency impairs nerve and heart function, causing Beriberi.",
                "வைட்டமின் $\\text{B}_1$ (தயமின்) குறைபாட்டால் நரம்பு மற்றும் இதயப் பாதிப்புடன் கூடிய பெரிபெரி நோய் ஏற்படுகிறது.",
            ),
            (
                "Pellagra (characterized by dermatitis, diarrhoea, and dementia) is caused by the deficiency of:",
                "பெலாக்ரா (தோல் அழற்சி, வயிற்றுப்போக்கு, மறதி) என்ற நோய் எந்த வைட்டமின் குறைபாட்டால் ஏற்படுகிறது?",
                "Vitamin $\\text{B}_3$ (Niacin)",
                "வைட்டமின் $\\text{B}_3$ (நியாசின்)",
                [
                    ("Vitamin $\\text{B}_1$ (Thiamine)", "வைட்டமின் $\\text{B}_1$ (தயமின்)"),
                    ("Vitamin $\\text{C}$ (Ascorbic acid)", "வைட்டமின் $\\text{C}$ (அஸ்கார்பிக் அமிலம்)"),
                    ("Vitamin $\\text{D}$ (Calciferol)", "வைட்டமின் $\\text{D}$ (கால்சிஃபெரால்)"),
                ],
                "Niacin (Vitamin $\\text{B}_3$) deficiency causes Pellagra ('3Ds': Dermatitis, Diarrhoea, Dementia).",
                "வைட்டமின் $\\text{B}_3$ (நியாசின்) குறைபாட்டால் பெலாக்ரா நோய் ஏற்படுகிறது.",
            ),
            (
                "Which vitamin contains the metal Cobalt and prevents Pernicious Anaemia?",
                "கோபால்ட் (Cobalt) உலோகத்தைக் கொண்டுள்ளதும் பெர்னீசியஸ் இரத்த சோகையைத் தடுப்பதுமான வைட்டமின் எது?",
                "Vitamin $\\text{B}_{12}$ (Cyanocobalamin)",
                "வைட்டமின் $\\text{B}_{12}$ (சயனோகோபாலமின்)",
                [
                    ("Vitamin $\\text{B}_2$ (Riboflavin)", "வைட்டமின் $\\text{B}_2$ (ரிபோஃபிளேவின்)"),
                    ("Vitamin $\\text{E}$ (Tocopherol)", "வைட்டமின் $\\text{E}$ (டோக்கோஃபெரால்)"),
                    ("Vitamin $\\text{K}$ (Phylloquinone)", "வைட்டமின் $\\text{K}$ (ஃபைல்லோகுயினோன்)"),
                ],
                "Vitamin $\\text{B}_{12}$ (cyanocobalamin) contains cobalt and is essential for RBC maturation; deficiency causes pernicious anaemia.",
                "வைட்டமின் $\\text{B}_{12}$ (சயனோகோபாலமின்) கோபால்ட் உலோகத்தைக் கொண்டுள்ளது; இதன் குறைபாட்டால் பெர்னீசியஸ் அனீமியா ஏற்படுகிறது.",
            ),
            (
                "Scurvy (bleeding gums and delayed wound healing) is caused by the deficiency of:",
                "ஈறுகளில் இரத்தக் கசிவு மற்றும் காயம் ஆறுதல் தாமதமாகும் 'ஸ்கர்வி' (Scurvy) நோய் எந்த வைட்டமின் குறைபாட்டால் ஏற்படுகிறது?",
                "Vitamin C (Ascorbic acid)",
                "வைட்டமின் C (அஸ்கார்பிக் அமிலம்)",
                [
                    ("Vitamin A", "வைட்டமின் A"),
                    ("Vitamin D", "வைட்டமின் D"),
                    ("Vitamin K", "வைட்டமின் K"),
                ],
                "Vitamin C (Ascorbic acid), abundant in citrus fruits and amla, is essential for collagen synthesis; its lack causes scurvy.",
                "நெல்லிக்காய் மற்றும் சிட்ரஸ் பழங்களில் உள்ள வைட்டமின் C (அஸ்கார்பிக் அமிலம்) குறைபாட்டால் ஸ்கர்வி ஏற்படுகிறது.",
            ),
            (
                "Deficiency of Vitamin D (Calciferol) in children causes _____ and in adults causes _____.",
                "வைட்டமின் D (கால்சிஃபெரால்) குறைபாட்டால் குழந்தைகளுக்கு _____ நோயும், பெரியவர்களுக்கு _____ நோயும் ஏற்படுகிறது.",
                "Rickets; Osteomalacia",
                "ரிக்கெட்ஸ்; ஆஸ்டியோமலேசியா",
                [
                    ("Scurvy; Beriberi", "ஸ்கர்வி; பெரிபெரி"),
                    ("Kwashiorkor; Marasmus", "குவாஷியோர்கர்; மராஸ்மஸ்"),
                    ("Goitre; Anaemia", "காய்டர்; இரத்த சோகை"),
                ],
                "Vitamin D helps absorb calcium and phosphorus for bone mineralization; deficiency leads to bow-legged rickets in children and soft bones (osteomalacia) in adults.",
                "வைட்டமின் D எலும்பு வளர்ச்சிக்குத் தேவையான கால்சியத்தை உறிஞ்ச உதவுகிறது; குறைபாட்டால் குழந்தைகளுக்கு ரிக்கெட்ஸும் பெரியவர்களுக்கு ஆஸ்டியோமலேசியாவும் ஏற்படும்.",
            ),
            (
                "Which vitamin is essential for normal blood clotting?",
                "இரத்தம் உறைவதற்கு (Blood clotting) அத்தியாவசியமான வைட்டமின் எது?",
                "Vitamin K (Phylloquinone)",
                "வைட்டமின் K (ஃபைல்லோகுயினோன்)",
                [
                    ("Vitamin E (Tocopherol)", "வைட்டமின் E (டோக்கோஃபெரால்)"),
                    ("Vitamin C (Ascorbic acid)", "வைட்டமின் C (அஸ்கார்பிக் அமிலம்)"),
                    ("Vitamin $\\text{B}_1$ (Thiamine)", "வைட்டமின் $\\text{B}_1$ (தயமின்)"),
                ],
                "Vitamin K is required by the liver to synthesize prothrombin and other clotting factors; its deficiency causes haemorrhage.",
                "கல்லீரலில் புரோத்ராம்பின் உற்பத்திக்கு வைட்டமின் K தேவைப்படுகிறது; இதன் குறைபாட்டால் இரத்தம் உறைவது தாமதமாகும்.",
            ),
            (
                "Which group of vitamins are fat-soluble?",
                "கீழ்க்கண்டவற்றுள் கொழுப்பில் கரையும் வைட்டமின்கள் (Fat-soluble vitamins) யாவை?",
                "Vitamins A, D, E, and K",
                "வைட்டமின்கள் A, D, E மற்றும் K",
                [
                    ("Vitamins B-complex and C", "வைட்டமின்கள் B-காம்ப்ளக்ஸ் மற்றும் C"),
                    ("Vitamins A, B, and C", "வைட்டமின்கள் A, B மற்றும் C"),
                    ("Vitamins C, D, and K", "வைட்டமின்கள் C, D மற்றும் K"),
                ],
                "Vitamins A, D, E, K are fat-soluble (stored in liver/adipose tissue), whereas Vitamin B-complex and Vitamin C are water-soluble.",
                "வைட்டமின்கள் A, D, E, K கொழுப்பில் கரையும் வைட்டமின்கள்; B மற்றும் C நீரில் கரையும் வைட்டமின்கள் ஆகும்.",
            ),
            (
                "Deficiency of Vitamin $\\text{B}_2$ (Riboflavin) causes cracking at the corners of the mouth, known as:",
                "வைட்டமின் $\\text{B}_2$ (ரிபோஃபிளேவின்) குறைபாட்டால் வாயின் ஓரங்களில் வெடிப்பு ஏற்படும் நிலை எவ்வாறு அழைக்கப்படுகிறது?",
                "Cheilosis (Ariboflavinosis)",
                "கீலோசிஸ் (Cheilosis)",
                [
                    ("Xerophthalmia", "ஜீரோப்தால்மியா"),
                    ("Pellagra", "பெலாக்ரா"),
                    ("Haemophilia", "ஹீமோஃபீலியா"),
                ],
                "Vitamin $\\text{B}_2$ (Riboflavin) deficiency leads to cheilosis (fissures at mouth corners) and glossitis.",
                "வைட்டமின் $\\text{B}_2$ (ரிபோஃபிளேவின்) குறைபாட்டால் வாயின் ஓரங்களில் புண் மற்றும் வெடிப்பு (கீலோசிஸ்) ஏற்படுகிறது.",
            ),
            (
                "Which vitamin is known as the 'Anti-sterility Vitamin'?",
                "'மலட்டுத்தன்மை நீக்கும் வைட்டமின்' (Anti-sterility vitamin) என அழைக்கப்படுவது எது?",
                "Vitamin E (Tocopherol)",
                "வைட்டமின் E (டோக்கோஃபெரால்)",
                [
                    ("Vitamin A", "வைட்டமின் A"),
                    ("Vitamin K", "வைட்டமின் K"),
                    ("Vitamin D", "வைட்டமின் D"),
                ],
                "Vitamin E (Tocopherol) is an antioxidant essential for reproductive health; its deficiency causes reproductive sterility in animals.",
                "வைட்டமின் E (டோக்கோஃபெரால்) இனப்பெருக்க ஆரோக்கியத்திற்கு உதவுவதால் மலட்டுத்தன்மை நீக்கும் வைட்டமின் எனப்படுகிறது.",
            ),
            (
                "Kwashiorkor in young children (characterized by swollen belly and oedema) is caused by severe deficiency of:",
                "குழந்தைகளில் வயிறு வீக்கம் மற்றும் உடல் வீக்கத்துடன் காணப்படும் 'குவாஷியோர்கர்' (Kwashiorkor) நோய் எதன் குறைபாட்டால் ஏற்படுகிறது?",
                "Proteins",
                "புரதங்கள் (Proteins)",
                [
                    ("Carbohydrates only", "கார்போஹைட்ரேட்டுகள் மட்டும்"),
                    ("Vitamin C", "வைட்டமின் C"),
                    ("Iodine", "அயோடின்"),
                ],
                "Kwashiorkor is protein deficiency (1–5 years), whereas Marasmus is deficiency of both proteins and total calories (carbohydrates/fats).",
                "புரதக் குறைபாட்டால் குவாஷியோர்கரும், புரதம் மற்றும் கார்போஹைட்ரேட் (கலோரி) குறைபாட்டால் மராஸ்மஸும் ஏற்படுகின்றன.",
            ),
        ],
    )

    # --- 5. Microorganisms & Human Diseases ---
    _add_batch(
        qs,
        "Microorganisms",
        "Samacheer Kalvi Class 8 Science - Ch. 16: Microorganisms",
        [
            (
                "Tuberculosis (TB) is caused by which bacterium?",
                "காசநோயை (Tuberculosis) ஏற்படுத்தும் பாக்டீரியா எது?",
                "*Mycobacterium tuberculosis*",
                "மைக்கோபாக்டீரியம் டியூபர்குளோசிஸ் (*Mycobacterium tuberculosis*)",
                [
                    ("*Vibrio cholerae*", "விப்ரியோ காலரே"),
                    ("*Salmonella typhi*", "சால்மோனெல்லா டைஃபி"),
                    ("*Clostridium tetani*", "கிளாஸ்ட்ரிடியம் டெட்டானி"),
                ],
                "Robert Koch discovered *Mycobacterium tuberculosis*; BCG vaccine protects against TB.",
                "ராபர்ட் கோச் கண்டறிந்த மைக்கோபாக்டீரியம் டியூபர்குளோசிஸ் காசநோயை ஏற்படுத்துகிறது; இதற்கு BCG தடுப்பூசி போடப்படுகிறது.",
            ),
            (
                "Which diagnostic test is commonly used to confirm Typhoid fever (caused by *Salmonella typhi*)?",
                "சால்மோனெல்லா டைஃபி (*Salmonella typhi*) ஏற்படுத்தும் டைபாய்டு காய்ச்சலை உறுதிசெய்யும் சோதனை எது?",
                "Widal test",
                "வைடல் சோதனை (Widal test)",
                [
                    ("ELISA test", "எலிசா சோதனை"),
                    ("Mantoux test", "மான்டூக்ஸ் சோதனை"),
                    ("Western blot", "வெஸ்டர்ன் பிளாட்"),
                ],
                "Widal test detects typhoid antibodies; ELISA screens HIV/AIDS; Mantoux test screens tuberculosis.",
                "வைடல் சோதனை டைபாய்டுக்கும், எலிசா (ELISA) HIV-க்கும், மான்டூக்ஸ் சோதனை காசநோய்க்கும் பயன்படுகின்றன.",
            ),
            (
                "Malaria is caused by the protozoan *Plasmodium* and transmitted by the bite of:",
                "பிளாஸ்மோடியம் என்ற புரோட்டோசோவாவால் ஏற்படும் மலேரியா நோயைப் பரப்பும் கொசு எது?",
                "Female *Anopheles* mosquito",
                "பெண் அனாஃபிலஸ் (Anopheles) கொசு",
                [
                    ("Female *Aedes aegypti* mosquito", "பெண் ஏடிஸ் எஜிப்டி கொசு"),
                    ("Female *Culex* mosquito", "பெண் கியூலெக்ஸ் கொசு"),
                    ("Tsetse fly", "செட்சி ஈ"),
                ],
                "Female *Anopheles* transmits malaria; *Aedes aegypti* transmits dengue/chikungunya; *Culex* transmits filariasis (elephantiasis).",
                "பெண் அனாஃபிலஸ் மலேரியாவையும், ஏடிஸ் எஜிப்டி டெங்கு/சிக்குன்குனியாவையும், கியூலெக்ஸ் யானைக்கால் நோயையும் பரப்புகின்றன.",
            ),
            (
                "Dengue fever (break-bone fever), which drastically reduces blood platelet count, is transmitted by:",
                "இரத்தத் தட்டுகளின் எண்ணிக்கையைக் குறைக்கும் டெங்கு காய்ச்சலைப் பரப்பும் கொசு எது?",
                "*Aedes aegypti* mosquito",
                "ஏடிஸ் எஜிப்டி (*Aedes aegypti*) கொசு",
                [
                    ("*Anopheles* mosquito", "அனாஃபிலஸ் கொசு"),
                    ("*Culex* mosquito", "கியூலெக்ஸ் கொசு"),
                    ("Sandfly", "மணல் ஈ"),
                ],
                "Dengue virus (DEN 1–4) is transmitted during daytime by *Aedes aegypti* mosquitoes breeding in clean stagnant water.",
                "டெங்கு வைரஸை நல்ல தேங்கிய நீரில் வளரும் ஏடிஸ் எஜிப்டி கொசு பகலில் கடித்துப் பரப்புகிறது.",
            ),
            (
                "Who discovered the first antibiotic, Penicillin, from the fungus *Penicillium notatum* in 1928?",
                "1928-இல் பெனிசிலியம் நொட்டேட்டம் பூஞ்சையிலிருந்து முதல் ஆன்டிபயாடிக்கான பெனிசிலினைக் கண்டறிந்தவர் யார்?",
                "Alexander Fleming",
                "அலெக்சாண்டர் ஃபிளெமிங்",
                [
                    ("Edward Jenner", "எட்வர்ட் ஜென்னர்"),
                    ("Louis Pasteur", "லூயிஸ் பாஸ்டர்"),
                    ("Jonas Salk", "ஜோனாஸ் சால்க்"),
                ],
                "Alexander Fleming discovered penicillin in 1928; Edward Jenner developed the smallpox vaccine; Jonas Salk developed the polio vaccine.",
                "அலெக்சாண்டர் ஃபிளெமிங் பெனிசிலினைக் கண்டறிந்தார்; எட்வர்ட் ஜென்னர் பெரியம்மை தடுப்பூசியைக் கண்டறிந்தார்.",
            ),
            (
                "Who is regarded as the 'Father of Vaccination' for developing the smallpox vaccine in 1796?",
                "1796-இல் பெரியம்மை தடுப்பூசியைக் கண்டறிந்து 'தடுப்பூசியின் தந்தை' என அழைக்கப்படுபவர் யார்?",
                "Edward Jenner",
                "எட்வர்ட் ஜென்னர்",
                [
                    ("Louis Pasteur", "லூயிஸ் பாஸ்டர்"),
                    ("Robert Koch", "ராபர்ட் கோச்"),
                    ("Alexander Fleming", "அலெக்சாண்டர் ஃபிளெமிங்"),
                ],
                "Edward Jenner observed that milkmaids exposed to cowpox were immune to smallpox and pioneered vaccination.",
                "பசுவம்மைக்கு ஆளானவர்களுக்குப் பெரியம்மை வராததைக் கண்டறிந்து முதல் தடுப்பூசியை உருவாக்கியவர் எட்வர்ட் ஜென்னர்.",
            ),
            (
                "HIV (Human Immunodeficiency Virus), the causative agent of AIDS, primarily attacks which cells of the human immune system?",
                "எய்ட்ஸ் (AIDS) நோயை உண்டாக்கும் HIV வைரஸ் மனித நோய் எதிர்ப்பு மண்டலத்தின் எந்த செல்களை முதன்மையாகத் தாக்குகிறது?",
                "Helper T-lymphocytes (CD4+ T-cells)",
                "உதவி T-லிம்போசைட்டுகள் (CD4+ T-செல்கள்)",
                [
                    ("Red blood corpuscles (RBCs)", "இரத்த சிவப்பணுக்கள்"),
                    ("Platelets", "இரத்தத் தட்டுகள்"),
                    ("Neurons", "நரம்பு செல்கள்"),
                ],
                "HIV is a retrovirus (RNA virus with reverse transcriptase) that destroys CD4+ helper T-cells, weakening immunity.",
                "HIV என்பது ஒரு ரெட்ரோவைரஸ் ஆகும்; இது உதவி T-லிம்போசைட்டுகளை அழித்து நோய் எதிர்ப்பு சக்தியைக் குறைக்கிறது.",
            ),
            (
                "Cholera is an acute diarrhoeal disease caused by the comma-shaped bacterium:",
                "கமா வடிவ பாக்டீரியாவால் ஏற்படும் கடுமையான வயிற்றுப்போக்கு நோயான காலராவை உண்டாக்கும் நுண்ணுயிரி எது?",
                "*Vibrio cholerae*",
                "விப்ரியோ காலரே (*Vibrio cholerae*)",
                [
                    ("*Mycobacterium leprae*", "மைக்கோபாக்டீரியம் லெப்ரே"),
                    ("*Treponema pallidum*", "டிரிபோனிமா பாலிடம்"),
                    ("*Bordetella pertussis*", "போர்டெடெல்லா பெர்டுசிஸ்"),
                ],
                "*Vibrio cholerae* spreads through contaminated water and food, causing severe dehydration treated with ORS.",
                "அசுத்தமான நீர் மற்றும் உணவின் மூலம் பரவும் விப்ரியோ காலரே பாக்டீரியா காலராவை உண்டாக்குகிறது.",
            ),
            (
                "Which disease is caused by a fungus (*Trichophyton* / *Microsporum*) affecting skin, scalp, and nails?",
                "தோல், உச்சந்தலை மற்றும் நகங்களைப் பாதிக்கும் பூஞ்சை (*Trichophyton*) நோய் எது?",
                "Ringworm (Tinea)",
                "படர்தாமரை (Ringworm)",
                [
                    ("Amoebiasis", "அமீபியாசிஸ்"),
                    ("Poliomyelitis", "போலியோ"),
                    ("Tetanus", "டெட்டனஸ்"),
                ],
                "Ringworm is a fungal dermatophyte infection (not caused by a worm), forming itchy circular patches on the skin.",
                "படர்தாமரை என்பது பூஞ்சையால் (டிரைக்கோஃபைட்டான்) ஏற்படும் தோல் நோயாகும்.",
            ),
            (
                "Which bacterium converts milk into curd by producing lactic acid?",
                "லாக்டிக் அமிலத்தை உற்பத்தி செய்து பாலைத் தயிராக மாற்றும் பாக்டீரியா எது?",
                "*Lactobacillus*",
                "லாக்டோபேசில்லஸ் (*Lactobacillus*)",
                [
                    ("*Rhizobium*", "ரைசோபியம்"),
                    ("*Escherichia coli*", "எஸ்செரிசியா கோலை"),
                    ("*Azotobacter*", "அசோடோபாக்டர்"),
                ],
                "*Lactobacillus* ferments milk lactose into lactic acid, which coagulates milk protein (casein) into curd.",
                "லாக்டோபேசில்லஸ் பாக்டீரியா பாலிலுள்ள லாக்டோஸை லாக்டிக் அமிலமாக மாற்றிப் பாலைத் தயிராக்குகிறது.",
            ),
            (
                "The triple antigen vaccine DPT provides immunity against which three bacterial diseases?",
                "DPT முத்தடுப்பூசி எந்த மூன்று பாக்டீரியா நோய்களுக்கு எதிராகப் பாதுகாப்பளிக்கிறது?",
                "Diphtheria, Pertussis (Whooping cough), and Tetanus",
                "டிப்தீரியா (தொண்டை அடைப்பான்), பெர்டுசிஸ் (கக்குவான் இருமல்) மற்றும் டெட்டனஸ் (இசிவு நோய்)",
                [
                    ("Dengue, Polio, and Typhoid", "டெங்கு, போலியோ மற்றும் டைபாய்டு"),
                    ("Diarrhoea, Pneumonia, and Tuberculosis", "வயிற்றுப்போக்கு, நிமோனியா மற்றும் காசநோய்"),
                    ("Diphtheria, Plague, and Tetanus", "டிப்தீரியா, பிளேக் மற்றும் டெட்டனஸ்"),
                ],
                "DPT stands for Diphtheria, Pertussis (whooping cough), and Tetanus.",
                "DPT என்பது டிப்தீரியா, பெர்டுசிஸ் (கக்குவான் இருமல்) மற்றும் டெட்டனஸ் ஆகிய மூன்று நோய்களுக்கான தடுப்பூசியாகும்.",
            ),
            (
                "Rabies (Hydrophobia) is caused by a virus transmitted primarily through the saliva of:",
                "நீர் வெறுப்பு நோய் எனப்படும் ரேபிஸ் (Rabies) வைரஸ் முதன்மையாக எதன் உமிழ்நீர் வழியாகப் பரவுகிறது?",
                "Infected rabid dogs (and mammals)",
                "வெறிநாய் (மற்றும் நோய்த்தொற்றுள்ள பாலூட்டிகள்) கடிப்பதால்",
                [
                    ("Mosquitoes", "கொசுக்கள்"),
                    ("Houseflies", "வீட்டு ஈக்கள்"),
                    ("Contaminated water", "அசுத்தமான நீர்"),
                ],
                "Rabies (Lyssavirus) affects the central nervous system; Louis Pasteur developed the first rabies vaccine.",
                "ரேபிஸ் வைரஸ் மத்திய நரம்பு மண்டலத்தைப் பாதிக்கிறது; இதற்கான தடுப்பூசியை லூயிஸ் பாஸ்டர் உருவாக்கினார்.",
            ),
            (
                "Kala-azar (Visceral Leishmaniasis) is caused by *Leishmania donovani* and transmitted by:",
                "லீஷ்மேனியா டோனோவானி (*Leishmania donovani*) ஏற்படுத்தும் காலா-அசார் நோயைப் பரப்பும் பூச்சி எது?",
                "Sandfly (*Phlebotomus*)",
                "மணல் ஈ (Sandfly)",
                [
                    ("Tsetse fly", "செட்சி ஈ"),
                    ("Rat flea", "எலித் தெள்ளு"),
                    ("Anopheles mosquito", "அனாஃபிலஸ் கொசு"),
                ],
                "Sandfly transmits Kala-azar; Tsetse fly transmits African sleeping sickness (*Trypanosoma*); Rat flea transmits Plague.",
                "மணல் ஈ காலா-அசார் நோயையும், செட்சி ஈ தூக்க நோயையும், எலித் தெள்ளு பிளேக் நோயையும் பரப்புகின்றன.",
            ),
            (
                "Pasteurization of milk involves heating milk to $72^\\circ\\text{C}$ for $15$ seconds (or $63^\\circ\\text{C}$ for $30$ min) and rapidly cooling it in order to:",
                "பாலைப் பாஸ்டரைசேஷன் (Pasteurization) செய்து உடனடியாகக் குளிரூட்டுவதன் நோக்கம் என்ன?",
                "Kill harmful pathogenic microbes without spoiling taste or nutrients",
                "பாலின் சுவை மற்றும் சத்துக்கள் கெடாமல் நோய்க்கிருமிகளை அழிக்க",
                [
                    ("Convert milk into cheese", "பாலை பாலாடைக்கட்டியாக மாற்ற"),
                    ("Remove all proteins from milk", "பாலிலுள்ள புரதங்களை நீக்க"),
                    ("Increase fat percentage", "கொழுப்பு அளவை அதிகரிக்க"),
                ],
                "Developed by Louis Pasteur, pasteurization destroys disease-causing bacteria while preserving milk quality.",
                "லூயிஸ் பாஸ்டர் உருவாக்கிய பாஸ்டரைசேஷன் முறை பாலின் சத்து கெடாமல் தீங்கு விளைவிக்கும் பாக்டீரியாக்களை அழிக்கிறது.",
            ),
        ],
    )

    # --- 6. Genetics & Evolution ---
    _add_batch(
        qs,
        "Genetics",
        "Samacheer Kalvi Class 10 Science - Ch. 18: Genetics",
        [
            (
                "Who is regarded as the 'Father of Genetics' for his hybridization experiments on garden pea (*Pisum sativum*)?",
                "தோட்டப் பட்டாணிச் செடியில் (*Pisum sativum*) கலப்பின ஆய்வுகளை நடத்தி 'மரபியலின் தந்தை' எனப் போற்றப்படுபவர் யார்?",
                "Gregor Johann Mendel",
                "கிரிகர் ஜோகன் மெண்டல்",
                [
                    ("Charles Darwin", "சார்லஸ் டார்வின்"),
                    ("Hugo de Vries", "ஹியூகோ டி விரிஸ்"),
                    ("Thomas Hunt Morgan", "தாமஸ் ஹன்ட் மார்கன்"),
                ],
                "Gregor Mendel formulated the Law of Dominance, Law of Segregation, and Law of Independent Assortment using pea plants.",
                "கிரிகர் மெண்டல் பட்டாணிச் செடி ஆய்வுகள் மூலம் ஓங்குத்தன்மை விதி, தனித்துப்பிரிதல் விதி மற்றும் சார்பின்றி ஒதுங்குதல் விதியை வழங்கினார்.",
            ),
            (
                "What are the phenotypic and genotypic ratios of a Mendel's monohybrid cross in the $F_2$ generation respectively?",
                "மெண்டலின் ஒருபண்புக் கலப்பின் $F_2$ தலைமுறையில் புறத்தோற்ற விகிதம் மற்றும் மரபணு விகிதம் முறையே யாவை?",
                "$3:1$ and $1:2:1$",
                "$3:1$ மற்றும் $1:2:1$",
                [
                    ("$9:3:3:1$ and $3:1$", "$9:3:3:1$ மற்றும் $3:1$"),
                    ("$1:2:1$ and $3:1$", "$1:2:1$ மற்றும் $3:1$"),
                    ("$1:1$ and $3:1$", "$1:1$ மற்றும் $3:1$"),
                ],
                "In $F_2$ of a monohybrid cross ($Tt \\times Tt$), phenotypes are $3$ Tall : $1$ Dwarf ($3:1$) and genotypes are $1\\,TT : 2\\,Tt : 1\\,tt$ ($1:2:1$).",
                "ஒருபண்புக் கலப்பின் $F_2$ தலைமுறையில் புறத்தோற்ற விகிதம் $3:1$ மற்றும் மரபணு விகிதம் $1:2:1$ ஆகும்.",
            ),
            (
                "What is the phenotypic ratio obtained in the $F_2$ generation of Mendel's dihybrid cross?",
                "மெண்டலின் இருபண்புக் கலப்பின் (Dihybrid cross) $F_2$ தலைமுறையில் கிடைக்கும் புறத்தோற்ற விகிதம் என்ன?",
                "$9:3:3:1$",
                "$9:3:3:1$",
                [
                    ("$3:1$", "$3:1$"),
                    ("$1:2:1$", "$1:2:1$"),
                    ("$9:7$", "$9:7$"),
                ],
                "A dihybrid cross ($RrYy \\times RrYy$) yields $9$ round-yellow : $3$ round-green : $3$ wrinkled-yellow : $1$ wrinkled-green.",
                "இருபண்புக் கலப்பின் $F_2$ தலைமுறையில் $9:3:3:1$ என்ற புறத்தோற்ற விகிதம் கிடைக்கிறது.",
            ),
            (
                "Who proposed the double-helix model of DNA structure in 1953?",
                "1953-இல் DNA-வின் இரட்டைச் சுருள் (Double helix) மாதிரியை முன்மொழிந்தவர்கள் யார்?",
                "James Watson and Francis Crick",
                "ஜேம்ஸ் வாட்சன் மற்றும் பிரான்சிஸ் கிரிக்",
                [
                    ("Mendel and Darwin", "மெண்டல் மற்றும் டார்வின்"),
                    ("Schleiden and Schwann", "ஷ்லீடன் மற்றும் ஷ்வான்"),
                    ("Khorana and Nirenberg", "கொரானா மற்றும் நிரன்பெர்க்"),
                ],
                "Watson and Crick proposed the DNA double-helix model based on X-ray diffraction data from Rosalind Franklin and Maurice Wilkins.",
                "ரோசலின்ட் பிராங்க்ளின் மற்றும் வில்கின்ஸின் எக்ஸ்-கதிர் தரவுகளின் அடிப்படையில் வாட்சன் மற்றும் கிரிக் DNA இரட்டைச் சுருள் மாதிரியை உருவாக்கினர்.",
            ),
            (
                "Which nitrogenous base is found in RNA in place of Thymine (T) present in DNA?",
                "DNA-வில் உள்ள தைமினுக்கு (T) பதிலாக RNA-வில் காணப்படும் நைட்ரஜன் காரம் எது?",
                "Uracil (U)",
                "யுராசில் (Uracil - U)",
                [
                    ("Adenine (A)", "அடினைன் (A)"),
                    ("Guanine (G)", "குவானைன் (G)"),
                    ("Cytosine (C)", "சைட்டோசின் (C)"),
                ],
                "DNA contains A, T, G, C (with deoxyribose sugar), whereas RNA contains A, U, G, C (with ribose sugar).",
                "DNA-வில் A, T, G, C காரங்களும், RNA-வில் தைமினுக்குப் பதிலாக யுராசிலும் (A, U, G, C) உள்ளன.",
            ),
            (
                "According to Chargaff's base-pairing rule in double-stranded DNA, Adenine (A) pairs with Thymine (T) via _____ hydrogen bonds, and Guanine (G) pairs with Cytosine (C) via _____ hydrogen bonds.",
                "இரட்டை இழை DNA-வில் அடினைன் (A) தைமினுடன் (T) _____ ஹைட்ரஜன் பிணைப்புகளாலும், குவானைன் (G) சைட்டோசினுடன் (C) _____ ஹைட்ரஜன் பிணைப்புகளாலும் இணைகிறது.",
                "$2$ and $3$",
                "$2$ மற்றும் $3$",
                [
                    ("$3$ and $2$", "$3$ மற்றும் $2$"),
                    ("$1$ and $2$", "$1$ மற்றும் $2$"),
                    ("$2$ and $2$", "$2$ மற்றும் $2$"),
                ],
                "In DNA, $\\text{A}=\\text{T}$ has 2 hydrogen bonds and $\\text{G}\\equiv\\text{C}$ has 3 hydrogen bonds.",
                "DNA-வில் $\\text{A}=\\text{T}$ இடையே 2 ஹைட்ரஜன் பிணைப்புகளும், $\\text{G}\\equiv\\text{C}$ இடையே 3 ஹைட்ரஜன் பிணைப்புகளும் உள்ளன.",
            ),
            (
                "How many chromosomes are present in a normal human somatic (body) cell?",
                "சாதாரண மனிதனின் உடல் செல்லில் (Somatic cell) எத்தனை குரோமோசோம்கள் உள்ளன?",
                "$46$ ($23$ pairs: $22$ pairs autosomes + $1$ pair allosomes)",
                "$46$ ($23$ இணைகள்: $22$ இணை உடலக் குரோமோசோம்கள் + $1$ இணை பால் குரோமோசோம்)",
                [
                    ("$23$ chromosomes total", "மொத்தம் $23$ குரோமோசோம்கள்"),
                    ("$44$ chromosomes total", "மொத்தம் $44$ குரோமோசோம்கள்"),
                    ("$48$ chromosomes total", "மொத்தம் $48$ குரோமோசோம்கள்"),
                ],
                "Human diploid somatic cells have $2n = 46$ chromosomes ($23$ pairs); gametes (sperm/egg) are haploid with $n = 23$.",
                "மனித உடல் செல்கள் $46$ ($23$ இணை) குரோமோசோம்களைக் கொண்டுள்ளன; இனச்செல்களில் $23$ குரோமோசோம்கள் மட்டுமே இருக்கும்.",
            ),
            (
                "Down's syndrome in humans is a chromosomal disorder caused by:",
                "மனிதர்களில் ஏற்படும் டவுன் சின்ட்ரோம் (Down's syndrome) என்ற குரோமோசோம் குறைபாடு எதனால் ஏற்படுகிறது?",
                "Trisomy of chromosome 21 (an extra copy of 21st chromosome; $47$ chromosomes)",
                "21-ஆவது குரோமோசோம் மும்மை நிலை (Trisomy 21; மொத்தம் $47$ குரோமோசோம்கள்)",
                [
                    ("Missing X chromosome ($45, \\text{XO}$)", "X குரோமோசோம் குறைவு ($45, \\text{XO}$)"),
                    ("Extra X chromosome in males ($47, \\text{XXY}$)", "ஆண்களில் கூடுதல் X குரோமோசோம் ($47, \\text{XXY}$)"),
                    ("Deletion of chromosome 5", "5-ஆவது குரோமோசோம் நீக்கம்"),
                ],
                "Down's syndrome is Trisomy 21 ($47$ chromosomes); Turner's syndrome is $45, \\text{XO}$; Klinefelter's syndrome is $47, \\text{XXY}$.",
                "21-ஆவது குரோமோசோம் 3 நகல்களாக இருப்பதால் (Trisomy 21) டவுன் சின்ட்ரோம் ஏற்படுகிறது.",
            ),
            (
                "Who proposed the Theory of Natural Selection in his famous book *Origin of Species* (1859)?",
                "1859-இல் *உயிரினங்களின் தோற்றம்* (Origin of Species) என்ற நூலில் இயற்கைத் தேர்வுக் கோட்பாட்டை வெளியிட்டவர் யார்?",
                "Charles Darwin",
                "சார்லஸ் டார்வின்",
                [
                    ("Jean-Baptiste Lamarck", "ஜீன்-பாப்டிஸ்ட் லாமார்க்"),
                    ("Gregor Mendel", "கிரிகர் மெண்டல்"),
                    ("Ernst Haeckel", "எர்னஸ்ட் ஹெக்கல்"),
                ],
                "Charles Darwin proposed evolution by Natural Selection ('survival of the fittest'); Lamarck proposed Inheritance of Acquired Characters.",
                "சார்லஸ் டார்வின் இயற்கைத் தேர்வுக் கோட்பாட்டையும், லாமார்க் பயன்பாடு மற்றும் பயன்படுத்தாமைக் கோட்பாட்டையும் முன்மொழிந்தனர்.",
            ),
            (
                "Forelimbs of human, bat, whale, and cheetah have similar bone structure but perform different functions. They are examples of:",
                "மனிதன், வௌவால், திமிங்கலம் மற்றும் சிறுத்தையின் முன்னங்கால்கள் ஒரே எலும்பு அமைப்பும் வெவ்வேறு பணிகளும் கொண்டவை; இவை எதற்கு எடுத்துக்காட்டு?",
                "Homologous organs (divergent evolution)",
                "அமைப்பு ஒத்த உறுப்புகள் (விரி பரிணாமம்)",
                [
                    ("Analogous organs (convergent evolution)", "செயல் ஒத்த உறுப்புகள் (குவி பரிணாமம்)"),
                    ("Vestigial organs", "எச்ச உறுப்புகள்"),
                    ("Atavistic organs", "முன்னோர் பண்பு மீட்சி உறுப்புகள்"),
                ],
                "Homologous organs share a common embryonic origin/structure but adapt to different functions; wings of insects and birds are analogous organs.",
                "அமைப்பு ஒத்த உறுப்புகள் பொதுவான மூதாதையரிலிருந்து தோன்றி வெவ்வேறு பணிகளைச் செய்கின்றன; பூச்சி மற்றும் பறவையின் இறக்கைகள் செயல் ஒத்த உறுப்புகள்.",
            ),
            (
                "The fossil bird *Archaeopteryx* is considered a connecting link between:",
                "தொல்லுயிர் எச்சப் பறவையான ஆர்க்கியாப்டெரிக்ஸ் (*Archaeopteryx*) எந்த இரு உயிரினக் குழுக்களுக்கு இடையிலான இணைப்பு உயிரியாகக் கருதப்படுகிறது?",
                "Reptiles and Birds (Aves)",
                "ஊர்வன மற்றும் பறவைகள்",
                [
                    ("Fishes and Amphibians", "மீன்கள் மற்றும் இருவாழ்விகள்"),
                    ("Amphibians and Reptiles", "இருவாழ்விகள் மற்றும் ஊர்வன"),
                    ("Reptiles and Mammals", "ஊர்வன மற்றும் பாலூட்டிகள்"),
                ],
                "*Archaeopteryx* possessed reptilian teeth, claws, and bony tail along with avian feathers and wings.",
                "ஆர்க்கியாப்டெரிக்ஸ் ஊர்வனவற்றின் பற்கள் மற்றும் வாலையும், பறவைகளின் இறகுகளையும் கொண்டிருந்ததால் இரண்டிற்கும் இணைப்பு உயிரியாகும்.",
            ),
        ],
    )

    # --- 7. Classification, Ecology & Biotechnology ---
    _add_batch(
        qs,
        "Breeding and Biotechnology",
        "Samacheer Kalvi Class 10 Science - Ch. 20: Breeding and Biotechnology",
        [
            (
                "Who proposed the Five Kingdom Classification (Monera, Protista, Fungi, Plantae, Animalia) in 1969?",
                "1969-இல் ஐந்து உலக வகைப்பாட்டை (மொனிரா, புரோட்டிஸ்டா, பூஞ்சை, தாவரங்கள், விலங்குகள்) முன்மொழிந்தவர் யார்?",
                "R. H. Whittaker",
                "ஆர். எச். விட்டேக்கர்",
                [
                    ("Carolus Linnaeus", "கரோலஸ் லின்னேயஸ்"),
                    ("Ernst Haeckel", "எர்னஸ்ட் ஹெக்கல்"),
                    ("Aristotle", "அரிஸ்டாட்டில்"),
                ],
                "R. H. Whittaker proposed the 5-kingdom system; Carolus Linnaeus introduced Binomial Nomenclature and the 2-kingdom system.",
                "ஆர். எச். விட்டேக்கர் ஐந்து உலக வகைப்பாட்டையும், கரோலஸ் லின்னேயஸ் இருசொற் பெயரிடு முறையையும் அறிமுகப்படுத்தினர்.",
            ),
            (
                "In an ecosystem, according to Lindeman's 10% Law, what percentage of energy is transferred from one trophic level to the next?",
                "சூழ்நிலை மண்டலத்தில் லிண்டேமானின் 10% விதிப்படி, ஒரு ஊட்ட மட்டத்திலிருந்து அடுத்த ஊட்ட மட்டத்திற்கு எத்தனை சதவீத ஆற்றல் கடத்தப்படுகிறது?",
                "$10\\%$",
                "$10\\%$",
                [
                    ("$50\\%$", "$50\\%$"),
                    ("$90\\%$", "$90\\%$"),
                    ("$1\\%$", "$1\\%$"),
                ],
                "Only about $10\\%$ of chemical energy is passed to the next trophic level, while $90\\%$ is lost as metabolic heat.",
                "ஒரு ஊட்ட மட்டத்திலிருந்து அடுத்த மட்டத்திற்கு $10\\%$ ஆற்றல் மட்டுமே செல்கிறது; மீதி $90\\%$ வெப்பமாக இழக்கப்படுகிறது.",
            ),
            (
                "Which symbiotic bacterium lives in the root nodules of leguminous plants and fixes atmospheric nitrogen?",
                "பயறு வகைத் தாவரங்களின் வேர் முடிச்சுகளில் கூட்டுயிரியாக வாழ்ந்து வளிமண்டல நைட்ரஜனை நிலைநிறுத்தும் பாக்டீரியா எது?",
                "*Rhizobium*",
                "ரைசோபியம் (*Rhizobium*)",
                [
                    ("*Lactobacillus*", "லாக்டோபேசில்லஸ்"),
                    ("*Pseudomonas*", "சூடோமோனாஸ்"),
                    ("*Streptococcus*", "ஸ்ட்ரெப்டோகாக்கஸ்"),
                ],
                "*Rhizobium* converts atmospheric $\\text{N}_2$ into usable ammonia/nitrates for legumes in exchange for shelter and carbohydrates.",
                "ரைசோபியம் பாக்டீரியா வளிமண்டல நைட்ரஜனை நைட்ரேட்டுகளாக மாற்றிப் பயறு வகைத் தாவரங்களுக்கு அளிக்கிறது.",
            ),
            (
                "In genetic engineering, which enzymes are called 'Molecular Scissors' because they cut DNA at specific recognition sequences?",
                "மரபணுப் பொறியியலில் DNA-வை குறிப்பிட்ட இடங்களில் வெட்டுவதால் 'மூலக்கூறு கத்தரிக்கோல்கள்' (Molecular scissors) எனப்படும் நொதிகள் யாவை?",
                "Restriction endonucleases",
                "ரெஸ்ட்ரிக்ஷன் எண்டோநியூக்ளியேஸ்கள்",
                [
                    ("DNA ligases", "DNA லிகேஸ்கள்"),
                    ("DNA polymerases", "DNA பாலிமரேஸ்கள்"),
                    ("Amylases", "அமைலேஸ்கள்"),
                ],
                "Restriction endonucleases cut DNA at specific palindromic sites, while DNA ligase acts as 'molecular glue' to join DNA fragments.",
                "ரெஸ்ட்ரிக்ஷன் எண்டோநியூக்ளியேஸ் DNA-வை வெட்டும் மூலக்கூறு கத்தரிக்கோலாகவும், DNA லிகேஸ் இணைக்கும் பசையாகவும் செயல்படுகிறது.",
            ),
            (
                "Bt cotton is a genetically modified pest-resistant crop containing a toxin gene (*cry* gene) from which bacterium?",
                "பூச்சி எதிர்ப்புத் திறன் கொண்ட மரபணு மாற்றப்பட்ட Bt பருத்தியில் எந்த பாக்டீரியாவின் மரபணு (*cry* gene) புகுத்தப்பட்டுள்ளது?",
                "*Bacillus thuringiensis*",
                "பேசில்லஸ் துரிஞ்சியென்சிஸ் (*Bacillus thuringiensis*)",
                [
                    ("*Agrobacterium tumefaciens*", "அக்ரோபாக்டீரியம் டியூமிஃபேசியன்ஸ்"),
                    ("*Escherichia coli*", "எஸ்செரிசியா கோலை"),
                    ("*Rhizobium leguminosarum*", "ரைசோபியம் லெகுமினோசரம்"),
                ],
                "The *cry* gene from *Bacillus thuringiensis* produces a crystal protein toxic to cotton bollworm larvae.",
                "பேசில்லஸ் துரிஞ்சியென்சிஸ் பாக்டீரியாவின் *cry* மரபணு பருத்திக் காய்ப்புழுவைக் கொல்லும் புரதத்தை உற்பத்தி செய்கிறது.",
            ),
            (
                "Golden Rice is a biofortified genetically modified rice variety enriched with:",
                "மரபணு மாற்றம் செய்யப்பட்ட 'தங்க அரிசி' (Golden Rice) எச்சத்து அதிகம் கொண்டதாக உருவாக்கப்பட்டுள்ளது?",
                "Beta-carotene (precursor of Vitamin A)",
                "பீட்டா-கரோட்டின் (வைட்டமின் A முன்னோடி)",
                [
                    ("Vitamin C", "வைட்டமின் C"),
                    ("Vitamin D", "வைட்டமின் D"),
                    ("Iron only", "இரும்பு மட்டும்"),
                ],
                "Golden Rice synthesizes beta-carotene (provitamin A) in the rice endosperm to combat Vitamin A deficiency blindness.",
                "வைட்டமின் A குறைபாட்டைப் போக்க அரிசியின் கருவூணில் பீட்டா-கரோட்டின் உற்பத்தி செய்யுமாறு தங்க அரிசி உருவாக்கப்பட்டது.",
            ),
            (
                "Dolly, the first cloned mammal created in 1996 by Ian Wilmut, was a:",
                "1996-இல் இயான் வில்முட் என்பவரால் குளோனிங் முறையில் உருவாக்கப்பட்ட முதல் பாலூட்டியான 'டாலி' (Dolly) எந்த விலங்கு?",
                "Sheep",
                "செம்மறி ஆடு (Sheep)",
                [
                    ("Cow", "பசு"),
                    ("Mouse", "எலி"),
                    ("Dog", "நாய்"),
                ],
                "Dolly the sheep was cloned via somatic cell nuclear transfer (SCNT) from an adult mammary gland cell at the Roslin Institute.",
                "டாலி என்ற செம்மறி ஆடு உடல் செல் உட்கரு மாற்றம் மூலம் குளோனிங் செய்யப்பட்ட முதல் பாலூட்டியாகும்.",
            ),
            (
                "Who is known as the 'Father of the Green Revolution in India'?",
                "'இந்தியப் பசுமைப் புரட்சியின் தந்தை' என அழைக்கப்படுபவர் யார்?",
                "Dr. M. S. Swaminathan",
                "டாக்டர் எம். எஸ். சுவாமிநாதன்",
                [
                    ("Dr. Norman Borlaug", "டாக்டர் நார்மன் போர்லாக்"),
                    ("Dr. Verghese Kurien", "டாக்டர் வர்கீஸ் குரியன்"),
                    ("Dr. Hargobind Khorana", "டாக்டர் ஹர்கோவிந்த் கொரானா"),
                ],
                "Dr. M. S. Swaminathan led India's Green Revolution (high-yielding wheat/rice); Norman Borlaug is Father of the global Green Revolution; Verghese Kurien led the White Revolution.",
                "எம். எஸ். சுவாமிநாதன் இந்தியப் பசுமைப் புரட்சியின் தந்தை; நார்மன் போர்லாக் உலகப் பசுமைப் புரட்சியின் தந்தை; வர்கீஸ் குரியன் வெண்மைப் புரட்சியின் தந்தை.",
            ),
            (
                "Which technique is used in forensic science to identify individuals using unique VNTR patterns in DNA?",
                "தடய அறிவியலில் DNA-வின் தனித்துவமான VNTR அமைப்புகள் மூலம் தனிநபரை அடையாளம் காணும் தொழில்நுட்பம் எது?",
                "DNA Fingerprinting (developed by Alec Jeffreys)",
                "DNA விரல்ரேகைத் தொழில்நுட்பம் (அலெக் ஜெஃப்ரீஸ்)",
                [
                    ("Gel electrophoresis only", "ஜெல் எலக்ட்ரோபோரேசிஸ் மட்டும்"),
                    ("Hybridization", "கலப்பினமாக்கல்"),
                    ("Tissue culture", "திசு வளர்ப்பு"),
                ],
                "Alec Jeffreys invented DNA fingerprinting using Variable Number of Tandem Repeats (VNTRs) for forensics and paternity testing.",
                "அலெக் ஜெஃப்ரீஸ் உருவாக்கிய DNA விரல்ரேகைத் தொழில்நுட்பம் குற்றவியல் மற்றும் தந்தைவழி ஆய்வுகளில் பயன்படுகிறது.",
            ),
            (
                "Undifferentiated cells capable of dividing indefinitely and differentiating into various specialized cell types are called:",
                "தொடர்ந்து பகுப்படைந்து உடலின் பல வகைச் சிறப்பு செல்களாக மாறும் திறன் கொண்ட வேறுபாடடையாத செல்கள் யாவை?",
                "Stem cells",
                "குருத்தணுக்கள் (Stem cells)",
                [
                    ("Somatic neurons", "நரம்பு செல்கள்"),
                    ("Red blood cells", "இரத்த சிவப்பணுக்கள்"),
                    ("Platelets", "இரத்தத் தட்டுகள்"),
                ],
                "Embryonic and adult stem cells have potency to regenerate damaged tissues and organs in regenerative medicine.",
                "குருத்தணுக்கள் (Stem cells) சேதமடைந்த திசுக்கள் மற்றும் உறுப்புகளைப் புதுப்பிக்கப் பயன்படும் மாறுபாடடையாத செல்கள் ஆகும்.",
            ),
            (
                "Excessive enrichment of lakes with nitrates and phosphates causing algal blooms and oxygen depletion is known as:",
                "ஏரிகளில் நைட்ரேட் மற்றும் பாஸ்பேட் உரங்கள் அதிகம் சேர்வதால் பாசிப் பெருக்கமும் ஆக்ஸிஜன் குறைபாடும் ஏற்படும் நிகழ்வு எது?",
                "Eutrophication",
                "மிகை ஊட்டமாதல் (Eutrophication)",
                [
                    ("Biomagnification", "உயிரிப் பெருக்கம்"),
                    ("Nitrification", "நைட்ரஜனாக்கம்"),
                    ("Afforestation", "காடு வளர்ப்பு"),
                ],
                "Eutrophication causes algal blooms that block sunlight and consume dissolved oxygen upon decay, killing aquatic life.",
                "மிகை ஊட்டமாதல் (Eutrophication) பாசிகளைப் பெருக்கி நீரில் கரைந்துள்ள ஆக்ஸிஜனைக் குறைத்து நீர்வாழ் உயிரினங்களை அழிக்கிறது.",
            ),
            (
                "The progressive increase in concentration of non-biodegradable pesticides like DDT at higher trophic levels of a food chain is called:",
                "உணவுச் சங்கிலியின் உயர்மட்ட ஊட்ட நிலைகளில் DDT போன்ற மக்காத பூச்சிக்கொல்லிகளின் செறிவு படிப்படியாக அதிகரிப்பது எவ்வாறு அழைக்கப்படுகிறது?",
                "Biomagnification (Biological magnification)",
                "உயிரிப் பெருக்கம் (Biomagnification)",
                [
                    ("Eutrophication", "மிகை ஊட்டமாதல்"),
                    ("Bioremediation", "உயிரித் தீர்வு"),
                    ("Composting", "உரமாக்கல்"),
                ],
                "Non-biodegradable toxins accumulate in fatty tissues and magnify up the food chain, affecting apex predators most severely.",
                "மக்காத நச்சுகள் உணவுச் சங்கிலியின் மேல் மட்ட உயிரினங்களில் அதிக செறிவுடன் சேர்வது உயிரிப் பெருக்கம் எனப்படும்.",
            ),
        ],
    )

    # --- 8. Additional Plant, Human & Ecology Biology (49 Qs to reach ~138 Biology Qs) ---
    _add_batch(
        qs,
        "Reproduction in Plants and Animals",
        "Samacheer Kalvi Class 10 Science - Ch. 17: Reproduction in Plants and Animals",
        [
            (
                "Double fertilization (syngamy + triple fusion) is a unique characteristic of which group of plants?",
                "இரட்டைக் கருவுறுதல் (Double fertilization) எந்தத் தாவரக் குழுவின் தனித்துவமான பண்பு?",
                "Angiosperms (Flowering plants)",
                "ஆஞ்சியோஸ்பெர்ம்கள் (பூக்கும் தாவரங்கள்)",
                [
                    ("Gymnosperms", "ஜிம்னோஸ்பெர்ம்கள்"),
                    ("Pteridophytes", "டெரிடோஃபைட்டுகள்"),
                    ("Bryophytes", "பிரையோஃபைட்டுகள்"),
                ],
                "In angiosperms, one male gamete fuses with the egg ($2n$ zygote) and the second fuses with two polar nuclei ($3n$ endosperm).",
                "பூக்கும் தாவரங்களில் ஒரு ஆண் இனச்செல் முட்டையுடனும் ($2n$), மற்றொன்று துருவ உட்கருக்களுடனும் ($3n$ கருவூண்) இணைவதால் இரட்டைக் கருவுறுதல் நிகழ்கிறது.",
            ),
            (
                "Pollination carried out by wind is termed _____, while pollination by insects is termed _____.",
                "காற்றின் மூலம் நடைபெறும் மகரந்தச்சேர்க்கை _____ எனவும், பூச்சிகளின் மூலம் நடைபெறும் மகரந்தச்சேர்க்கை _____ எனவும் அழைக்கப்படுகிறது.",
                "Anemophily; Entomophily",
                "அனிமோஃபிலி; எண்டமோஃபிலி",
                [
                    ("Hydrophily; Ornithophily", "ஹைட்ரோஃபிலி; ஆர்னிதோஃபிலி"),
                    ("Entomophily; Anemophily", "எண்டமோஃபிலி; அனிமோஃபிலி"),
                    ("Zoophily; Hydrophily", "சூஃபிலி; ஹைட்ரோஃபிலி"),
                ],
                "Anemophily = wind, Entomophily = insects, Hydrophily = water, Ornithophily = birds.",
                "காற்று = அனிமோஃபிலி, பூச்சி = எண்டமோஃபிலி, நீர் = ஹைட்ரோஃபிலி, பறவை = ஆர்னிதோஃபிலி.",
            ),
            (
                "In which part of the female reproductive system does fertilization normally occur in humans?",
                "மனிதப் பெண் இனப்பெருக்க மண்டலத்தில் கருவுறுதல் இயல்பாக எந்தப் பகுதியில் நடைபெறுகிறது?",
                "Fallopian tube (Oviduct / Ampulla)",
                "ஃபெலோபியன் குழாய் (அண்ட நாளம்)",
                [
                    ("Uterus", "கருப்பை"),
                    ("Ovary", "அண்டகம்"),
                    ("Cervix", "கருப்பை வாய்"),
                ],
                "Fertilization takes place in the ampulla of the fallopian tube, and the blastocyst subsequently implants in the uterine wall.",
                "கருவுறுதல் ஃபெலோபியன் குழாயில் நடைபெற்று, பின்னர் கருமுட்டை கருப்பைச் சுவரில் பதிந்து வளரும்.",
            ),
            (
                "Which organism reproduces asexually by budding?",
                "கீழ்க்கண்டவற்றுள் அரும்புதல் (Budding) மூலம் பாலிலா இனப்பெருக்கம் செய்யும் உயிரினம் எது?",
                "Yeast and *Hydra*",
                "ஈஸ்ட் மற்றும் ஹைட்ரா (*Hydra*)",
                [
                    ("*Amoeba*", "அமீபா"),
                    ("*Plasmodium*", "பிளாஸ்மோடியம்"),
                    ("*Spirogyra*", "ஸ்பைரோகைரா"),
                ],
                "Yeast and *Hydra* reproduce by budding; *Amoeba* by binary fission; *Plasmodium* by multiple fission; *Spirogyra* by fragmentation.",
                "ஈஸ்ட் மற்றும் ஹைட்ரா அரும்புதல் மூலமும், அமீபா இருசமப்பிளவு மூலமும், ஸ்பைரோகைரா துண்டாதல் மூலமும் இனப்பெருக்கம் செய்கின்றன.",
            ),
            (
                "Which plants are called the 'Amphibians of the Plant Kingdom' because they live on land but need water for fertilization?",
                "நிலத்தில் வாழ்ந்தாலும் கருவுறுதலுக்கு நீர் தேவைப்படுவதால் 'தாவர உலகின் இருவாழ்விகள்' என அழைக்கப்படுபவை எவை?",
                "Bryophytes (Mosses and Liverworts)",
                "பிரையோஃபைட்டுகள் (மாஸ்கள்)",
                [
                    ("Thallophytes (Algae)", "தாலோஃபைட்டுகள் (பாசிகள்)"),
                    ("Pteridophytes (Ferns)", "டெரிடோஃபைட்டுகள் (பெரணிகள்)"),
                    ("Gymnosperms", "ஜிம்னோஸ்பெர்ம்கள்"),
                ],
                "Bryophytes lack true vascular tissues and require a film of water for flagellated male gametes to swim to the egg.",
                "பிரையோஃபைட்டுகள் நிலத்தில் வளர்ந்தாலும் இனப்பெருக்கத்திற்கு நீர் அவசியம் என்பதால் தாவர உலகின் இருவாழ்விகள் எனப்படுகின்றன.",
            ),
            (
                "The opening and closing of stomata in plant leaves is regulated by:",
                "தாவர இலைகளில் இலைத்துளைகள் (Stomata) திறப்பதையும் மூடுவதையும் கட்டுப்படுத்தும் செல்கள் எவை?",
                "Guard cells",
                "காப்புச் செல்கள் (Guard cells)",
                [
                    ("Companion cells", "துணைச் செல்கள்"),
                    ("Sieve tubes", "சல்லடைக் குழாய்கள்"),
                    ("Root hairs", "வேர்த் தூவிகள்"),
                ],
                "When guard cells absorb water and become turgid, stomata open; when they lose water and become flaccid, stomata close.",
                "காப்புச் செல்கள் நீரை உறிஞ்சி விரைப்படையும்போது இலைத்துளை திறக்கும்; நீரை இழந்து சுருங்கும்போது மூடும்.",
            ),
            (
                "Which pigment gives tomatoes their red colour and carrots their orange colour respectively?",
                "தக்காளியின் சிவப்பு நிறத்திற்கும் கேரட்டின் ஆரஞ்சு நிறத்திற்கும் காரணமான நிறமிகள் முறையே யாவை?",
                "Lycopene and Beta-carotene",
                "லைக்கோபீன் மற்றும் பீட்டா-கரோட்டின்",
                [
                    ("Chlorophyll and Xanthophyll", "பச்சையம் மற்றும் சாந்தோஃபில்"),
                    ("Anthocyanin and Melanin", "ஆந்தோசயனின் மற்றும் மெலனின்"),
                    ("Haemoglobin and Bilirubin", "ஹீமோகுளோபின் மற்றும் பிலிரூபின்"),
                ],
                "Lycopene (a carotenoid) colours tomatoes red; beta-carotene colours carrots orange.",
                "தக்காளிக்கு லைக்கோபீனும், கேரட்டிற்கு பீட்டா-கரோட்டினும் நிறத்தைத் தருகின்றன.",
            ),
            (
                "In humans, gas exchange ($\\text{O}_2$ into blood and $\\text{CO}_2$ out) occurs across the thin moist walls of:",
                "மனித நுரையீரலில் ஆக்ஸிஜன் மற்றும் கார்பன் டை ஆக்சைடு வாயுப் பரிமாற்றம் எங்கு நடைபெறுகிறது?",
                "Alveoli",
                "காற்று நுண்ணறைகள் (Alveoli)",
                [
                    ("Trachea", "மூச்சுக்குழாய்"),
                    ("Bronchi", "மூச்சுக்கிளைக் குழல்கள்"),
                    ("Larynx", "குரல்வளை"),
                ],
                "Millions of tiny balloon-like alveoli provide an enormous surface area richly supplied with blood capillaries for diffusion of gases.",
                "லட்சக்கணக்கான காற்று நுண்ணறைகள் (Alveoli) இரத்த நுண்குழாய்களுடன் இணைந்து வாயுப் பரிமாற்றத்தை நிகழ்த்துகின்றன.",
            ),
            (
                "During strenuous exercise, anaerobic respiration in human skeletal muscles produces which substance causing muscle cramps?",
                "கடுமையான உடற்பயிற்சியின்போது மனித எலும்புத் தசைகளில் காற்றில்லா சுவாசத்தால் தசைப்பிடிப்பை ஏற்படுத்தும் பொருள் எது?",
                "Lactic acid",
                "லாக்டிக் அமிலம்",
                [
                    ("Ethanol", "எத்தனால்"),
                    ("Citric acid", "சிட்ரிக் அமிலம்"),
                    ("Urea", "யூரியா"),
                ],
                "Under oxygen deficit, muscle cells convert pyruvate into lactic acid, whose accumulation causes fatigue and cramps.",
                "ஆக்ஸிஜன் பற்றாக்குறையின்போது தசைகளில் லாக்டிக் அமிலம் சேர்வதால் தசைச் சோர்வும் பிடிப்பும் ஏற்படுகின்றன.",
            ),
            (
                "The junction between the axon terminal of one neuron and the dendrite of the next neuron is called:",
                "ஒரு நரம்பு செல்லின் ஆக்சான் முனைக்கும் அடுத்த நரம்பு செல்லின் டென்ட்ரைட்டிற்கும் இடையேயான இணைப்புப் பகுதி எது?",
                "Synapse",
                "சினாப்ஸ் (நரம்பிணைப்புப் பகுதி)",
                [
                    ("Node of Ranvier", "ரேன்வியர் கணு"),
                    ("Myelin sheath", "மையலின் உறை"),
                    ("Cyton", "சைட்டான்"),
                ],
                "Nerve impulses cross the synaptic cleft using chemical neurotransmitters like acetylcholine.",
                "சினாப்ஸ் இடைவெளியில் அசிட்டைல்கோலின் போன்ற நரம்புணர்வுக் கடத்திகள் மூலம் செய்திகள் கடத்தப்படுகின்றன.",
            ),
            (
                "Quick, automatic, involuntary responses to stimuli (like withdrawing a hand from a hot object) are controlled primarily by the:",
                "சூடான பொருளைத் தொட்டவுடன் கையை இழுப்பது போன்ற விரைவான அனிச்சைச் செயல்களைக் (Reflex actions) கட்டுப்படுத்துவது எது?",
                "Spinal cord",
                "தண்டுவடம் (Spinal cord)",
                [
                    ("Cerebrum", "பெருமூளை"),
                    ("Cerebellum", "சிறுமூளை"),
                    ("Pituitary gland", "பிட்யூட்டரி சுரப்பி"),
                ],
                "Reflex arcs route sensory input directly through the spinal cord to motor neurons for rapid protective response.",
                "அனிச்சைச் செயல்கள் மூளைக்குச் செல்லும் முன்பே தண்டுவடத்தின் வழியாக விரைவாக இயக்கப்பட்டு உடலைப் பாதுகாக்கின்றன.",
            ),
            (
                "Which pigment in human skin protects against harmful ultraviolet (UV) rays?",
                "தீங்கு விளைவிக்கும் புறஊதாக் (UV) கதிர்களிலிருந்து மனிதத் தோலைப் பாதுகாக்கும் நிறமி எது?",
                "Melanin",
                "மெலனின் (Melanin)",
                [
                    ("Keratin", "கெரட்டின்"),
                    ("Rhodopsin", "ரோடாப்சின்"),
                    ("Bilirubin", "பிலிரூபின்"),
                ],
                "Melanocytes in the epidermis produce melanin, which absorbs UV radiation and determines skin colour.",
                "தோலின் மெலனோசைட்டுகள் உற்பத்தி செய்யும் மெலனின் நிறமி புறஊதாக் கதிர்களை உறிஞ்சித் தோலைப் பாதுகாக்கிறது.",
            ),
            (
                "Which is the largest gland in the human body?",
                "மனித உடலில் உள்ள மிகப்பெரிய சுரப்பி எது?",
                "Liver",
                "கல்லீரல் (Liver)",
                [
                    ("Pancreas", "கணையம்"),
                    ("Thyroid gland", "தைராய்டு சுரப்பி"),
                    ("Pituitary gland", "பிட்யூட்டரி சுரப்பி"),
                ],
                "The liver (~1.5 kg) is the largest internal gland, performing bile production, detoxification, glycogen storage, and urea synthesis.",
                "கல்லீரல் மனித உடலின் மிகப்பெரிய சுரப்பியாகும்; இது பித்தநீர் உற்பத்தி, நச்சு நீக்கம் மற்றும் கிளைக்கோஜன் சேமிப்பைச் செய்கிறது.",
            ),
            (
                "Which is the longest bone and which is the smallest bone in the human body respectively?",
                "மனித உடலின் மிக நீளமான எலும்பு மற்றும் மிகச் சிறிய எலும்பு முறையே யாவை?",
                "Femur (thigh bone) and Stapes (middle ear)",
                "ஃபீமர் (தொடை எலும்பு) மற்றும் ஸ்டேபிஸ் (நடுச்செவி எலும்பு)",
                [
                    ("Humerus and Incus", "ஹியூமரஸ் மற்றும் இன்கஸ்"),
                    ("Tibia and Malleus", "டிபியா மற்றும் மாலியஸ்"),
                    ("Radius and Patella", "ரேடியஸ் மற்றும் பட்டெல்லா"),
                ],
                "Femur in the thigh is the longest and strongest bone; stapes (stirrup) in the middle ear is the smallest bone.",
                "தொடை எலும்பான ஃபீமர் மிக நீளமான எலும்பு; நடுச்செவியிலுள்ள ஸ்டேபிஸ் மிகச் சிறிய எலும்பு ஆகும்.",
            ),
            (
                "How many bones are present in an adult human skeleton?",
                "முதிர்ந்த மனிதனின் எலும்புக்கூட்டில் மொத்தம் எத்தனை எலும்புகள் உள்ளன?",
                "$206$",
                "$206$",
                [
                    ("$200$", "$200$"),
                    ("$212$", "$212$"),
                    ("$300$", "$300$"),
                ],
                "Newborns have around 300 bones, many of which fuse during growth to leave 206 bones in an adult.",
                "பிறந்த குழந்தைக்கு சுமார் 300 எலும்புகள் இருக்கும்; வளர்ச்சியின்போது பல எலும்புகள் இணைந்து பெரியவர்களுக்கு 206 எலும்புகளாகின்றன.",
            ),
            (
                "Which connective tissue connects bone to bone, and which connects muscle to bone respectively?",
                "எலும்பை எலும்புடன் இணைக்கும் இணைப்புத் திசு மற்றும் தசையை எலும்புடன் இணைக்கும் திசு முறையே யாவை?",
                "Ligament and Tendon",
                "தசைநார் (Ligament) மற்றும் தசைநாண் (Tendon)",
                [
                    ("Tendon and Ligament", "தசைநாண் மற்றும் தசைநார்"),
                    ("Cartilage and Areolar tissue", "குருத்தெலும்பு மற்றும் ஏரியோலார் திசு"),
                    ("Adipose and Lymph", "கொழுப்புத் திசு மற்றும் நிணநீர்"),
                ],
                "Ligaments (elastic) connect bone to bone at joints; tendons (strong fibrous) attach skeletal muscles to bones.",
                "எலும்பை எலும்புடன் இணைப்பது தசைநார் (Ligament); தசையை எலும்புடன் இணைப்பது தசைநாண் (Tendon).",
            ),
            (
                "The universal energy currency molecule produced during cellular respiration is:",
                "செல் சுவாசத்தின்போது உற்பத்தியாகும் 'செல்லின் ஆற்றல் நாணயம்' (Energy currency) எனப்படும் மூலக்கூறு எது?",
                "ATP (Adenosine Triphosphate)",
                "ATP (அடினோசின் ட்ரைபாஸ்பேட்)",
                [
                    ("DNA", "DNA"),
                    ("RNA", "RNA"),
                    ("ADP", "ADP"),
                ],
                "Hydrolysis of high-energy phosphate bonds in ATP releases energy to drive cellular processes.",
                "ATP மூலக்கூறின் பாஸ்பேட் பிணைப்புகள் உடையும்போது செல் செயல்பாடுகளுக்குத் தேவையான ஆற்றல் வெளியாகிறது.",
            ),
            (
                "Which mineral is essential for haemoglobin formation, whose deficiency causes Iron-deficiency Anaemia?",
                "ஹீமோகுளோபின் உற்பத்திக்கு அத்தியாவசியமானதும், குறைபாட்டால் இரத்த சோகையை (Anaemia) ஏற்படுத்துவதுமான கனிமம் எது?",
                "Iron ($\\text{Fe}$)",
                "இரும்பு ($\\text{Fe}$)",
                [
                    ("Calcium ($\\text{Ca}$)", "கால்சியம் ($\\text{Ca}$)"),
                    ("Potassium ($\\text{K}$)", "பொட்டாசியம் ($\\text{K}$)"),
                    ("Zinc ($\\text{Zn}$)", "துத்தநாகம் ($\\text{Zn}$)"),
                ],
                "Iron is the central oxygen-binding atom of haemoglobin; iron deficiency reduces RBC oxygen transport, causing anaemia.",
                "ஹீமோகுளோபினின் முக்கியக் கூறான இரும்பு குறைந்தால் ஆக்ஸிஜன் கடத்தல் குறைந்து இரத்த சோகை (அனீமியா) ஏற்படுகிறது.",
            ),
            (
                "Which plant is known as an insectivorous (carnivorous) plant because it traps insects to meet its nitrogen requirement?",
                "நைட்ரஜன் தேவையைப் பூர்த்தி செய்யப் பூச்சிகளைப் பிடித்து உண்ணும் பூச்சி உண்ணும் தாவரம் எது?",
                "*Nepenthes* (Pitcher plant) and *Drosera* (Sundew)",
                "நெப்பந்தஸ் (குடுவைத் தாவரம்) மற்றும் டிராசிரா",
                [
                    ("*Cuscuta*", "கஸ்குட்டா"),
                    ("*Opuntia*", "சப்பாத்திக்கள்ளி"),
                    ("*Eichhornia*", "ஆகாயத் தாமரை"),
                ],
                "Insectivorous plants like *Nepenthes*, *Drosera*, and *Venus flytrap* grow in nitrogen-poor soils and digest insects for nitrogen.",
                "நைட்ரஜன் குறைந்த மண்ணில் வளரும் நெப்பந்தஸ் மற்றும் டிராசிரா போன்ற தாவரங்கள் பூச்சிகளைப் பிடித்து நைட்ரஜனைப் பெறுகின்றன.",
            ),
            (
                "Lichens are classic examples of mutualism (symbiosis) between which two organisms?",
                "லைக்கன்கள் (Lichens) எந்த இரு உயிரினங்களுக்கு இடையேயான கூட்டுயிர் வாழ்க்கைக்குச் சிறந்த எடுத்துக்காட்டு?",
                "Algae and Fungi",
                "பாசிகள் (Algae) மற்றும் பூஞ்சைகள் (Fungi)",
                [
                    ("Bacteria and Viruses", "பாக்டீரியா மற்றும் வைரஸ்கள்"),
                    ("Mosses and Ferns", "மாஸ்கள் மற்றும் பெரணிகள்"),
                    ("Protozoa and Fungi", "புரோட்டோசோவா மற்றும் பூஞ்சைகள்"),
                ],
                "In lichens, algae (phycobiont) photosynthesize food while fungi (mycobiont) provide water, minerals, and shelter; lichens also act as $\\text{SO}_2$ air pollution indicators.",
                "லைக்கன்களில் பாசிகள் உணவைத் தயாரித்தும், பூஞ்சைகள் நீரையும் பாதுகாப்பையும் அளித்தும் வாழ்கின்றன; இவை $\\text{SO}_2$ மாசு காட்டிகள் ஆகும்.",
            ),
            (
                "In the human eye, which photoreceptor cells are responsible for colour vision in bright light and which for dim-light vision respectively?",
                "மனிதக் கண்ணின் விழித்திரையில் பிரகாசமான ஒளியில் நிறப் பார்வைக்கும், மங்கலான ஒளியில் பார்வைக்கும் உதவும் செல்கள் முறையே யாவை?",
                "Cones and Rods",
                "கூம்புச் செல்கள் (Cones) மற்றும் குச்சிச் செல்கள் (Rods)",
                [
                    ("Rods and Cones", "குச்சிச் செல்கள் மற்றும் கூம்புச் செல்கள்"),
                    ("Iris and Cornea", "ஐரிஸ் மற்றும் கார்னியா"),
                    ("Optic nerve and Lens", "பார்வை நரம்பு மற்றும் லென்ஸ்"),
                ],
                "Cones detect colours (red, green, blue) in bright light; rods contain rhodopsin for dim/night vision.",
                "கூம்புச் செல்கள் நிறங்களைப் பார்க்கவும், குச்சிச் செல்கள் மங்கலான ஒளியில் பார்க்கவும் உதவுகின்றன.",
            ),
            (
                "Which organelle in animal cells organizes spindle fibres during cell division (absent in higher plant cells)?",
                "விலங்கு செல்களில் செல் பகுப்பின்போது கதிர்கோல் இழைகளை (Spindle fibres) உருவாக்கும் நுண்ணுறுப்பு எது?",
                "Centrosome (Centrioles)",
                "சென்ட்ரோசோம் (சென்ட்ரியோல்கள்)",
                [
                    ("Plastids", "கணிகங்கள்"),
                    ("Cell wall", "செல் சுவர்"),
                    ("Glyoxysome", "கிளையாக்சிசோம்"),
                ],
                "Centrioles within the centrosome form asters and spindle fibres in animal cell mitosis and meiosis.",
                "விலங்கு செல்களில் உள்ள சென்ட்ரோசோம் (சென்ட்ரியோல்கள்) செல் பகுப்பின்போது கதிர்கோல் இழைகளை உருவாக்குகிறது.",
            ),
            (
                "What is the primary nitrogenous excretory waste in humans, birds/reptiles, and freshwater fishes respectively?",
                "மனிதர்கள், பறவைகள்/ஊர்வன மற்றும் நன்னீர் மீன்களின் முதன்மை நைட்ரஜன் கழிவுப்பொருள் முறையே யாவை?",
                "Urea, Uric acid, and Ammonia",
                "யூரியா, யூரிக் அமிலம் மற்றும் அம்மோனியா",
                [
                    ("Ammonia, Urea, and Uric acid", "அம்மோனியா, யூரியா மற்றும் யூரிக் அமிலம்"),
                    ("Uric acid, Urea, and Ammonia", "யூரிக் அமிலம், யூரியா மற்றும் அம்மோனியா"),
                    ("Urea, Ammonia, and Uric acid", "யூரியா, அம்மோனியா மற்றும் யூரிக் அமிலம்"),
                ],
                "Mammals are ureotelic (urea), birds/reptiles/insects are uricotelic (uric acid to conserve water), and bony fishes are ammonotelic (ammonia).",
                "பாலூட்டிகள் யூரியாவையும், பறவைகள்/ஊர்வன யூரிக் அமிலத்தையும், மீன்கள் அம்மோனியாவையும் வெளியேற்றுகின்றன.",
            ),
            (
                "Which hormone stimulates milk ejection and uterine contractions during childbirth?",
                "பிரசவத்தின்போது கருப்பைச் சுருக்கத்தையும் பால் சுரந்து வெளியேறுவதையும் தூண்டும் ஹார்மோன் எது?",
                "Oxytocin",
                "ஆக்ஸிடோசின் (Oxytocin)",
                [
                    ("Thyroxine", "தைராக்சின்"),
                    ("Insulin", "இன்சுலின்"),
                    ("Glucagon", "குளுக்கோகான்"),
                ],
                "Oxytocin, released by the posterior pituitary, triggers uterine contractions during labour and milk let-down.",
                "பின்புற பிட்யூட்டரி வெளியிடும் ஆக்ஸிடோசின் பிரசவ வலியையும் பால் வெளியேற்றத்தையும் தூண்டுகிறது.",
            ),
            (
                "Which blood cells are called 'Soldiers of the Body' because they defend against pathogens?",
                "நோய்க்கிருமிகளை எதிர்த்துப் போராடுவதால் 'உடலின் போர்வீரர்கள்' என அழைக்கப்படும் இரத்த அணுக்கள் எவை?",
                "White Blood Corpuscles (WBCs / Leucocytes)",
                "இரத்த வெள்ளையணுக்கள் (WBC / லியூக்கோசைட்டுகள்)",
                [
                    ("Red Blood Corpuscles (RBCs)", "இரத்த சிவப்பணுக்கள்"),
                    ("Platelets", "இரத்தத் தட்டுகள்"),
                    ("Plasma proteins", "பிளாஸ்மா புரதங்கள்"),
                ],
                "WBCs (neutrophils, lymphocytes, monocytes) engulf microbes by phagocytosis and produce antibodies.",
                "இரத்த வெள்ளையணுக்கள் நோய்க்கிருமிகளை விழுங்கி அழித்தும், ஆன்டிபாடிகளை உருவாக்கியும் உடலைப் பாதுகாக்கின்றன.",
            ),
            (
                "In which part of the human digestive tract does maximum absorption of digested food occur?",
                "மனித செரிமான மண்டலத்தில் செரிக்கப்பட்ட உணவு அதிகபட்சமாக எந்தப் பகுதியில் உறிஞ்சப்படுகிறது?",
                "Small intestine (via villi)",
                "சிறுகுடல் (குடல் உறிஞ்சிகள் மூலம்)",
                [
                    ("Stomach", "இரைப்பை"),
                    ("Large intestine", "பெருங்குடல்"),
                    ("Oesophagus", "உணவுக்குழாய்"),
                ],
                "Finger-like projections called villi and microvilli in the small intestine vastly increase surface area for nutrient absorption.",
                "சிறுகுடலில் உள்ள விரல் போன்ற குடல் உறிஞ்சிகள் (Villi) செரிக்கப்பட்ட உணவை இரத்தத்தில் உறிஞ்சுகின்றன.",
            ),
            (
                "Which scientist discovered blood groups (A, B, O) in humans in 1900?",
                "1900-இல் மனித இரத்த வகைகளை (A, B, O) கண்டறிந்த விஞ்ஞானி யார்?",
                "Karl Landsteiner",
                "கார்ல் லேண்ட்ஸ்டீனர்",
                [
                    ("William Harvey", "வில்லியம் ஹார்வி"),
                    ("Louis Pasteur", "லூயிஸ் பாஸ்டர்"),
                    ("Robert Hooke", "ராபர்ட் ஹூக்"),
                ],
                "Karl Landsteiner discovered the ABO blood group system (and later the Rh factor); William Harvey discovered blood circulation.",
                "கார்ல் லேண்ட்ஸ்டீனர் ABO இரத்த வகைகளையும், வில்லியம் ஹார்வி இரத்த ஓட்ட மண்டலத்தையும் கண்டறிந்தனர்.",
            ),
            (
                "Which process enables green plants to bend towards sunlight?",
                "பசுந்தாவரங்கள் சூரிய ஒளியை நோக்கி வளையும் நிகழ்வு எவ்வாறு அழைக்கப்படுகிறது?",
                "Positive phototropism",
                "நேர் ஒளிச்சார்பசைவு (Positive phototropism)",
                [
                    ("Positive geotropism", "நேர் புவிச்சார்பசைவு"),
                    ("Hydrotropism", "நீர்ச்சார்பசைவு"),
                    ("Thigmotropism", "தொடுசார்பசைவு"),
                ],
                "Shoots show positive phototropism (grow toward light) and negative geotropism, whereas roots show positive geotropism.",
                "தாவரத் தண்டு ஒளியை நோக்கி வளர்வது நேர் ஒளிச்சார்பசைவு; வேர் பூமியை நோக்கி வளர்வது நேர் புவிச்சார்பசைவு.",
            ),
            (
                "The movement of water molecules across a semi-permeable membrane from a region of higher water concentration to lower water concentration is:",
                "அரைகடத்து சவ்வின் வழியாக நீர் மூலக்கூறுகள் அதிக செறிவிலிருந்து குறைந்த செறிவிற்கு நகரும் நிகழ்வு எது?",
                "Osmosis",
                "சவ்வூடுபரவல் (Osmosis)",
                [
                    ("Active transport", "செயல்மிகு கடத்தல்"),
                    ("Transpiration", "நீராவிப்போக்கு"),
                    ("Plasmolysis", "பிளாஸ்மா சிதைவு"),
                ],
                "Osmosis is passive diffusion of solvent (water) across a selectively permeable membrane along its concentration gradient.",
                "அரைகடத்து சவ்வின் வழியாக நீர் மூலக்கூறுகள் செறிவு அதிகமான பகுதியிலிருந்து குறைவான பகுதிக்கு நகர்வது சவ்வூடுபரவல் எனப்படும்.",
            ),
            (
                "Which branch of biology deals with the study of fossils?",
                "தொல்லுயிர் எச்சங்களைப் (Fossils) பற்றிப் படிக்கும் உயிரியல் பிரிவு எது?",
                "Palaeontology",
                "தொல்லுயிரியல் (Palaeontology)",
                [
                    ("Ecology", "சூழ்நிலையியல்"),
                    ("Cytology", "செல்லியல்"),
                    ("Mycology", "பூஞ்சையியல்"),
                ],
                "Palaeontology studies fossils to reconstruct evolutionary history; cytology studies cells; mycology studies fungi.",
                "தொல்லுயிர் எச்சங்களைப் பற்றிப் படிப்பது தொல்லுயிரியல் (Palaeontology); செல்களைப் படிப்பது செல்லியல் (Cytology).",
            ),
            (
                "Which hormone secreted by the parathyroid gland increases blood calcium levels?",
                "பாராதைராய்டு சுரப்பியால் சுரக்கப்பட்டு இரத்தத்தில் கால்சியம் அளவை அதிகரிக்கும் ஹார்மோன் எது?",
                "Parathormone (PTH)",
                "பாராதார்மோன் (PTH)",
                [
                    ("Calcitonin", "கால்சிடோனின்"),
                    ("Insulin", "இன்சுலின்"),
                    ("Aldosterone", "ஆல்டோஸ்டிரோன்"),
                ],
                "Parathormone (PTH) raises blood $\\text{Ca}^{2+}$ levels, acting antagonistically to calcitonin from the thyroid.",
                "பாராதார்மோன் இரத்த கால்சியம் அளவை அதிகரிக்கும்; தைராய்டு சுரக்கும் கால்சிடோனின் அதனைக் குறைக்கும்.",
            ),
            (
                "World Environment Day is observed every year on:",
                "உலக சுற்றுச்சூழல் தினம் (World Environment Day) ஆண்டுதோறும் எப்போது அனுசரிக்கப்படுகிறது?",
                "June 5",
                "ஜூன் 5",
                [
                    ("April 22", "ஏப்ரல் 22"),
                    ("March 22", "மார்ச் 22"),
                    ("September 16", "செப்டம்பர் 16"),
                ],
                "June 5 is World Environment Day; April 22 is Earth Day; March 22 is World Water Day; September 16 is World Ozone Day.",
                "ஜூன் 5 உலக சுற்றுச்சூழல் தினம்; ஏப்ரல் 22 புவி தினம்; மார்ச் 22 உலக நீர் தினம்; செப்டம்பர் 16 உலக ஓசோன் தினம்.",
            ),
            (
                "Which type of immunity is acquired when a person receives a vaccine containing weakened or killed pathogens?",
                "வலுவிழந்த அல்லது கொல்லப்பட்ட நோய்க்கிருமிகள் கொண்ட தடுப்பூசியைப் போடுவதால் கிடைக்கும் நோய் எதிர்ப்பு சக்தி எது?",
                "Artificial active immunity",
                "செயற்கை செயல்மிகு நோய் எதிர்ப்பு சக்தி (Artificial active immunity)",
                [
                    ("Natural passive immunity", "இயற்கை மந்த நோய் எதிர்ப்பு சக்தி"),
                    ("Artificial passive immunity", "செயற்கை மந்த நோய் எதிர்ப்பு சக்தி"),
                    ("Innate immunity", "பிறவி நோய் எதிர்ப்பு சக்தி"),
                ],
                "Vaccines stimulate the host's own immune system to produce antibodies and memory cells (artificial active immunity).",
                "தடுப்பூசி நம் உடலே ஆன்டிபாடிகள் மற்றும் நினைவுச் செல்களை உருவாக்கத் தூண்டுவதால் இது செயற்கை செயல்மிகு நோய் எதிர்ப்பு சக்தியாகும்.",
            ),
            (
                "Which enzyme in human tears and saliva destroys bacterial cell walls as a first line of innate defence?",
                "மனிதக் கண்ணீர் மற்றும் உமிழ்நீரில் காணப்பட்டு பாக்டீரியாக்களின் செல் சுவரை அழிக்கும் நொதி எது?",
                "Lysozyme",
                "லைசோசைம் (Lysozyme)",
                [
                    ("Pepsin", "பெப்சின்"),
                    ("Rennin", "ரெனின்"),
                    ("Trypsin", "டிரிப்சின்"),
                ],
                "Lysozyme hydrolyzes peptidoglycan in bacterial cell walls, providing chemical innate immunity.",
                "கண்ணீர் மற்றும் உமிழ்நீரில் உள்ள லைசோசைம் பாக்டீரியாவின் செல் சுவரைச் சிதைத்து பாதுகாப்பளிக்கிறது.",
            ),
            (
                "The botanical name of the Indian medicinal plant Tulsi (Holy Basil) is:",
                "துளசி (Holy Basil) என்ற மருத்துவத் தாவரத்தின் தாவரவியல் பெயர் என்ன?",
                "*Ocimum tenuiflorum* (*Ocimum sanctum*)",
                "ஆசிமம் டெனுயிஃபுளோரம் (*Ocimum tenuiflorum* / *Ocimum sanctum*)",
                [
                    ("*Azadirachta indica*", "அசாடிராக்டா இண்டிகா"),
                    ("*Aloe vera*", "அலோவேரா"),
                    ("*Hibiscus rosa-sinensis*", "ஹைபிஸ்கஸ் ரோசா-சைனென்சிஸ்"),
                ],
                "*Ocimum sanctum* is Tulsi; *Azadirachta indica* is Neem; *Hibiscus rosa-sinensis* is Shoe-flower.",
                "துளசியின் தாவரவியல் பெயர் ஆசிமம் சாங்க்டம் (*Ocimum sanctum*); வேம்பின் பெயர் *Azadirachta indica*.",
            ),
            (
                "Which heart valve separates the left atrium from the left ventricle?",
                "இடது ஆரிக்கிளுக்கும் இடது வென்ட்ரிக்கிளுக்கும் இடையே அமைந்துள்ள இதய வால்வு எது?",
                "Bicuspid valve (Mitral valve)",
                "ஈரிதழ் வால்வு (மிட்ரல் வால்வு)",
                [
                    ("Tricuspid valve", "மூவிதழ் வால்வு"),
                    ("Pulmonary semilunar valve", "நுரையீரல் அரைச்சந்திர வால்வு"),
                    ("Aortic semilunar valve", "மகாதமனி அரைச்சந்திர வால்வு"),
                ],
                "The bicuspid (mitral) valve guards the left atrioventricular opening, while the tricuspid valve guards the right side.",
                "இடது ஆரிக்கிள்-வென்ட்ரிக்கிள் இடையே ஈரிதழ் (மிட்ரல்) வால்வும், வலது புறத்தில் மூவிதழ் வால்வும் உள்ளன.",
            ),
            (
                "Which blood-clotting disorder is an X-linked recessive genetic disease known as 'Bleeder's disease'?",
                "இரத்தம் உறையாமல் தொடர்ந்து வெளியேறும் X-குரோமோசோம் சார்ந்த மரபணு நோய் ('இரத்த ஒழுக்கு நோய்') எது?",
                "Haemophilia",
                "ஹீமோஃபீலியா (Haemophilia)",
                [
                    ("Sickle cell anaemia", "அரிவாள் செல் இரத்த சோகை"),
                    ("Thalassemia", "தலசீமியா"),
                    ("Albinism", "அல்பினிசம்"),
                ],
                "Haemophilia is caused by deficiency of clotting factor VIII or IX encoded on the X chromosome.",
                "X-குரோமோசோம் குறைபாட்டால் இரத்த உறைவுக் காரணி இல்லாமல் போகும் மரபணு நோய் ஹீமோஃபீலியா ஆகும்.",
            ),
            (
                "Which medicinal plant yields Quinine, historically used to treat Malaria?",
                "மலேரியா நோய்க்கு மருந்தாகப் பயன்படும் குயினைன் (Quinine) எந்த மரத்தின் பட்டையிலிருந்து பெறப்படுகிறது?",
                "*Cinchona* tree bark",
                "சின்கோனா (*Cinchona*) மரப்பட்டை",
                [
                    ("Neem bark", "வேப்பமரப் பட்டை"),
                    ("Eucalyptus leaf", "யூகலிப்டஸ் இலை"),
                    ("Banyan root", "ஆலமர வேர்"),
                ],
                "Quinine is an antimalarial alkaloid extracted from the bark of *Cinchona* trees.",
                "சின்கோனா மரத்தின் பட்டையிலிருந்து மலேரியாவைக் குணப்படுத்தும் குயினைன் மருந்து எடுக்கப்படுகிறது.",
            ),
            (
                "In the human ear, which fluid-filled spiral organ converts sound vibrations into nerve impulses?",
                "மனித உட்செவியில் ஒலி அதிர்வுகளை நரம்புத் தூண்டல்களாக மாற்றும் நத்தை வடிவ உறுப்பு எது?",
                "Cochlea",
                "காக்ளியா (நத்தையெலும்பு)",
                [
                    ("Pinna", "வெளிச்செவி"),
                    ("Tympanum (Eardrum)", "செவிப்பறை"),
                    ("Eustachian tube", "யூஸ்டேசியன் குழாய்"),
                ],
                "The organ of Corti inside the spiral cochlea converts mechanical vibrations into electrical signals sent via the auditory nerve.",
                "உட்செவியில் உள்ள நத்தை வடிவ காக்ளியா (கார்ட்டி உறுப்பு) ஒலி அதிர்வுகளை நரம்புத் தூண்டல்களாக மாற்றுகிறது.",
            ),
            (
                "Which organism is called the 'Farmer's Friend' because it aerates soil and produces nutrient-rich vermicompost?",
                "மண்ணைக் காற்றோட்டமாக்கி வளமான மண்புழு உரத்தை உருவாக்குவதால் 'உழவனின் நண்பன்' என அழைக்கப்படும் உயிரினம் எது?",
                "Earthworm (*Lampito mauritii* / *Eisenia fetida*)",
                "மண்புழு (Earthworm)",
                [
                    ("Termite", "கரையான்"),
                    ("Leech", "அட்டை"),
                    ("Roundworm", "உருளைப்புழு"),
                ],
                "Earthworms belong to Phylum Annelida; their burrowing aerates soil and their castings enrich soil fertility.",
                "வளைத்தசைப் புழுக்கள் தொகுதியைச் சேர்ந்த மண்புழு மண்ணை வளமாக்குவதால் உழவனின் நண்பன் எனப்படுகிறது.",
            ),
            (
                "Which part of the seed develops into the future root and which into the future shoot during germination?",
                "விதை முளைத்தலின்போது விதையின் எந்தப் பகுதி வேராகவும், எந்தப் பகுதி தண்டாகவும் வளர்கிறது?",
                "Radicle develops into root; Plumule develops into shoot",
                "முளைவேர் (Radicle) வேராகவும்; முளைக்குருத்து (Plumule) தண்டாகவும் வளரும்",
                [
                    ("Plumule into root; Radicle into shoot", "முளைக்குருத்து வேராகவும்; முளைவேர் தண்டாகவும்"),
                    ("Cotyledon into root; Testa into shoot", "வித்திலை வேராகவும்; விதை உறை தண்டாகவும்"),
                    ("Endosperm into root; Hilum into shoot", "கருவூண் வேராகவும்; விதைத் தழும்பு தண்டாகவும்"),
                ],
                "In an embryo, the radicle emerges first to form the root system, while the plumule grows upward to form the shoot.",
                "விதை முளைக்கும்போது முளைவேர் (Radicle) வேராகவும், முளைக்குருத்து (Plumule) தண்டாகவும் வளர்கிறது.",
            ),
            (
                "Which process is used by *Amoeba* to engulf food particles using temporary finger-like projections called pseudopodia?",
                "அமீபா போலி்க்கால்கள் (Pseudopodia) மூலம் உணவுத் துகள்களை விழுங்கும் முறை எவ்வாறு அழைக்கப்படுகிறது?",
                "Phagocytosis (Endocytosis)",
                "ஃபாகோசைட்டோசிஸ் (செல் விழுங்குதல்)",
                [
                    ("Photosynthesis", "ஒளிச்சேர்க்கை"),
                    ("Transpiration", "நீராவிப்போக்கு"),
                    ("Chemosynthesis", "வேதிச்சேர்க்கை"),
                ],
                "*Amoeba* extends pseudopodia around food particles to form a food vacuole via phagocytosis.",
                "அமீபா போலிக்கால்கள் மூலம் உணவைச் சூழ்ந்து உணவுக் குமிழ் உருவாக்கி விழுங்குவது ஃபாகோசைட்டோசிஸ் எனப்படும்.",
            ),
            (
                "Which hormone is produced commercially using recombinant DNA (rDNA) technology in *E. coli* bacteria to treat diabetes?",
                "நீரிழிவு நோய்க்குச் சிகிச்சையளிக்க மறுசேர்க்கை DNA (rDNA) தொழில்நுட்பம் மூலம் *E. coli* பாக்டீரியாவில் உற்பத்தி செய்யப்படும் ஹார்மோன் எது?",
                "Human Insulin (Humulin)",
                "மனித இன்சுலின் (ஹியூமுலின் - Humulin)",
                [
                    ("Adrenaline", "அட்ரினலின்"),
                    ("Thyroxine", "தைராக்சின்"),
                    ("Oestrogen", "ஈஸ்ட்ரோஜன்"),
                ],
                "Humulin (recombinant human insulin) was the first genetically engineered pharmaceutical approved for human use (1982).",
                "மறுசேர்க்கை DNA தொழில்நுட்பத்தில் உருவாக்கப்பட்ட முதல் மனித ஹார்மோன் மருந்து ஹியூமுலின் (மனித இன்சுலின்) ஆகும்.",
            ),
        ],
    )

    return qs


def generate_questions() -> list[dict]:
    """Generate 390+ unique, bilingual TNTET Paper 2 Science MCQs (Classes 6-10)."""
    questions: list[dict] = []
    questions.extend(_physics_conceptual())
    questions.extend(_physics_numericals())
    questions.extend(_chemistry_conceptual())
    questions.extend(_chemistry_more_conceptual_and_numericals())
    questions.extend(_biology_part_a())
    questions.extend(_biology_part_b())
    return questions
