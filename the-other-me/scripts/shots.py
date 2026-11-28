# Shot prompts for "The Other Me" (free Sana model via Pollinations).
# Consistency strategy: face close-ups (s1, s6, s8) share one seed and one base prompt;
# other shots favour hands, silhouettes, backs and reflections.
DARK = "low-key cinematic night scene, mostly black frame, deep shadows, chiaroscuro"
CHAR = ("young Moroccan man age 25, olive-brown skin, short dark curly hair, short trimmed black beard, "
        "brown eyes, charcoal grey hoodie")
STYLE = ("35mm film still from an independent psychological drama, muted desaturated colors, "
         "shallow depth of field, heavy film grain, realistic skin texture, subtle restrained emotion")
FACE = f"{DARK}, tight close-up portrait of a {CHAR}, face half in shadow, lit by one dim warm bulb from above, dark bathroom, black background"
SHOTS = {
 "s1": f"{FACE}, tired heavy eyes staring blankly, exhausted at 2am, {STYLE}",
 "s2": f"{DARK}, a {CHAR} seen from behind standing at a small bathroom mirror, his face visible only in the mirror reflection, one dim warm bulb, {STYLE}",
 "s3": f"{DARK}, close-up of a young man's hands lacing running shoes on the edge of a bed before dawn, cold blue window light, grey hoodie sleeves, {STYLE}",
 "s4": f"{DARK}, small lone silhouette of a man in a hoodie seen from behind standing on a rooftop at night, Casablanca city lights far below, distant minaret, huge dark sky, {STYLE}",
 "s5": f"{DARK}, close-up of a man's hand holding a glowing smartphone in a dark room, thumb hovering over the screen, warm lamp bokeh behind, grey hoodie sleeve, {STYLE}",
 "s6": f"{FACE}, eyes glassy and wet holding back tears, jaw tight, {STYLE}",
 "s7": f"{DARK}, a young man in a hoodie standing in front of a dark window at night looking down, his faint reflection in the glass, blurred city lights outside, {STYLE}",
 "s8": f"{FACE}, the smallest tired sincere half-smile, {STYLE}",
}
