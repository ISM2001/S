# THE OTHER ME — 38-second vertical short film (9:16)

**Themes:** self-love, ambition, loneliness, the cost of constant self-improvement
**Runtime:** 38 s · **Format:** 9:16, 1080×1920, 24 fps · **Shots:** 8

---

## 1. Character bible (paste into every prompt)

> **Youssef**, a Moroccan man, 25. Warm olive-brown skin with natural texture and faint under-eye shadows. Short dark curly hair, slightly grown out on top, low fade on the sides. Neatly trimmed short black beard. Deep brown eyes, thick natural eyebrows, a tiny scar through the outer edge of his left eyebrow. Lean build. Wears a charcoal-grey heavyweight hoodie over a plain black t-shirt and a worn brown leather-strap watch on his left wrist. Natural, unretouched look, no makeup.

**Global style line (append to every shot prompt):**

> Ultra-realistic independent psychological drama, shot on 35mm, anamorphic lens look, shallow depth of field, natural night lighting, deep shadows with a single subtle warm practical light, muted desaturated palette, charcoal blacks, soft film grain, realistic skin pores and micro-expressions, restrained understated performance, slow deliberate camera movement, vertical 9:16 frame. No text, no glow effects, no flashy transitions.

---

## 2. Narration script (≈ 60 words, deep, close-mic, unhurried)

| Time | Line | Delivery |
|---|---|---|
| 0:02 | "Every night, I make him a promise…" | soft, almost private |
| 0:06 | "…the man I'm becoming." | beat after "him" |
| 0:09 | "Earlier mornings. Harder work. Fewer people." | flat, list-like |
| 0:14 | "I called it discipline." | slight self-awareness |
| 0:18 | "But somewhere between who I was… and who I'm trying to be…" | music begins to rise |
| 0:24 | "…I stopped checking on myself." | voice catches, not cracks |
| 0:28 | "I built a better version of me. And left the real one… alone." | peak of music |
| 0:33 | — *2 seconds of total silence* — | music cuts out |
| 0:35 | "Maybe loving yourself starts with coming back for him." | near-whisper, final |

---

## 3. Shot list

| # | Time | Shot | Visual prompt (add character bible + style line) |
|---|---|---|---|
| 1 | 0:00–0:05 | Extreme close-up, eyes | Youssef sits in a dark apartment at 2 a.m., face lit only by a cold laptop screen and a warm desk lamp behind him. Slow push-in on his tired eyes as he blinks slowly. Dust in the air. |
| 2 | 0:05–0:09 | Medium, mirror | Youssef stands at a bathroom mirror under a single dim warm bulb, looking at his reflection without expression. Camera slowly drifts sideways so we see both him and the reflection. The reflection feels a fraction more composed than he does. |
| 3 | 0:09–0:13 | Montage-feel single shot | Pre-dawn, blue-grey light through a window. Youssef laces running shoes on the edge of an unmade bed, phone face-down showing missed-call notification glow. Handheld, very slow. |
| 4 | 0:13–0:18 | Wide, city at night | Youssef alone on a rooftop terrace in a Moroccan city at night (Casablanca skyline, distant minaret, sodium streetlights), hoodie up, holding a cup of tea gone cold. Slow pull-back makes him small. |
| 5 | 0:18–0:23 | Close-up, phone | Over-the-shoulder close-up: his thumb hovers over a family group chat, unread messages, then he locks the phone. Warm lamp flare in soft focus. |
| 6 | 0:23–0:28 | Close-up, face, the revelation | Back at the mirror. His jaw tightens, eyes become glassy but no tears fall. He exhales through his nose, a tiny tremor in his lips. Camera holds almost still with a barely perceptible push-in. |
| 7 | 0:28–0:33 | Two-shot illusion | Through the dark window glass at night, his faint reflection stands beside the real Youssef, as if two versions of him. The reflection looks forward; the real him looks down. Slow focus pull from reflection to him. |
| 8 | 0:33–0:38 | Close-up, final | Silence. He lifts his eyes to the mirror and gives the smallest, tired, sincere half-smile at himself, as if seeing himself for the first time in a long while. The warm bulb flickers once. Hold, then cut to black. |

**End card (optional, 1 s, small white serif, center):** *come back for him.* — or nothing at all.

---

## 4. Audio design

- **Music prompt (instrumental, 40 s):**
  > Minimal melancholic solo felt piano, sparse single notes with long sustain, distant room reverb, a soft low ambient drone underneath. 0–17 s very sparse; 17–32 s slowly builds with added low strings and a deeper piano register, emotional but restrained; at 32 s stops completely into silence. No drums, no vocals, cinematic independent drama.
- **Ambience layers:** distant city hum, faint car passing at 0:13, refrigerator buzz in apartment, a far-off call-to-prayer echo very low under shot 4, wind on rooftop.
- **Mix:** narration −14 LUFS dialogue level, music ducked −6 dB under voice, all music and ambience cut to dead silence at 0:33, only room tone returns under the final line.

---

## 5. Generation plan (Higgsfield)

1. **Character reference sheet** — image model, 3:4, front / ¾ / profile of Youssef from the character bible. Approve one face before anything else.
2. **8 video clips** — `seedance_2_5`, mode `omni_reference`, 9:16, 1080p, 5 s each, `generate_audio: false`, character sheet passed as `image_references` on every shot for identity consistency.
3. **Narration** — `seed_audio`, deep male preset voice, `speech_rate` slightly slowed, script from §2 with pauses written as ellipses.
4. **Music** — `suno_music`, instrumental, 40 s, prompt from §4.
5. **Edit** — Editing Room / video-montage: straight cuts only, 6-frame dissolve max between shots 6→7, add grain, mix per §4, export 1080×1920.

**Status:** the connected Higgsfield account has 0 credits on the free plan and no unlimited allowance, so nothing was generated yet.
