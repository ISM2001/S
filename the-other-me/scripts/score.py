"""Synthesize the original score + ambience for "The Other Me" (no samples, no licences).
Usage: python3 score.py OUT_MUSIC.wav OUT_AMBIENCE.wav"""
import sys, numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
from scipy.io import wavfile
SR, DUR = 48000, 39.0
N = int(SR * DUR); t = np.arange(N) / SR
rng = np.random.default_rng(7)
CUT = 31.5          # music falls into silence here, before the final sentence
BUILD = 16.2        # emotional build starts here

def hz(m): return 440 * 2 ** ((m - 69) / 12)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)

def piano(m, length=6.0, vel=0.5):
    n = int(length * SR); tt = np.arange(n) / SR; f = hz(m); out = np.zeros(n)
    for k in range(1, 9):                          # slightly inharmonic partials, felt-piano damping
        fk = f * k * np.sqrt(1 + 0.0004 * k * k)
        if fk > 9000: break
        out += (0.6 ** (k - 1)) * np.sin(2 * np.pi * fk * tt) * np.exp(-tt * (0.7 + 0.9 * k) * (f / 260) ** 0.3)
    att = np.minimum(1, tt / 0.012)
    out = lp(out * att, 1800 + vel * 2500) * vel   # felt: dark, soft hammer
    return out

mus = np.zeros((2, N))
def place(sig, at, pan=0.0, gain=1.0):
    i = int(at * SR); j = min(N, i + len(sig)); s = sig[: j - i] * gain
    mus[0, i:j] += s * np.sqrt(0.5 * (1 - pan)); mus[1, i:j] += s * np.sqrt(0.5 * (1 + pan))

# --- sparse opening: A minor, single notes with long space
opening = [(1.0, 69, .45), (3.4, 64, .35), (5.6, 67, .40), (8.3, 64, .32), (10.2, 72, .38),
           (12.6, 71, .34), (14.6, 67, .30)]
for at, m, v in opening: place(piano(m, 7, v), at, pan=rng.uniform(-.3, .3))
for at, m in [(0.9, 45), (8.2, 41), (12.5, 43)]: place(piano(m, 8, .35), at, gain=.8)  # low roots

# --- build (16.2 -> 31.5): Am - F - C - G with rising density, deeper register
prog = [(45, [57, 60, 64]), (41, [57, 60, 65]), (48, [55, 60, 64]), (43, [55, 59, 62])]
at, step, ci = BUILD, 1.9, 0
while at < CUT - 0.3:
    root, chord = prog[ci % 4]
    prog_frac = (at - BUILD) / (CUT - BUILD)
    place(piano(root, 7, .35 + .25 * prog_frac), at, gain=.9)
    place(piano(root - 12, 7, .25 + .25 * prog_frac), at, gain=.7)
    for k, m in enumerate(chord):                                  # gentle arpeggio
        place(piano(m + (12 if prog_frac > .55 and k == 2 else 0), 6, .28 + .3 * prog_frac),
              at + .32 * (k + 1), pan=(k - 1) * .35)
    if prog_frac > .35:                                            # melody enters
        place(piano(chord[-1] + 12, 6, .3 + .3 * prog_frac), at + 1.25, pan=.15)
    at += step; step = max(1.35, step * .95); ci += 1

# --- string pad swell (detuned saws, low-passed), rises to the cut
pad = np.zeros(N)
seg = BUILD
for i, (root, chord) in enumerate(prog * 4):
    s0, s1 = int(seg * SR), int(min(CUT, seg + 3.8) * SR)
    if s0 >= s1: break
    tt = np.arange(s1 - s0) / SR
    for m in [root + 12] + chord:
        for d in (-0.08, 0.0, 0.07):
            ph = 2 * np.pi * hz(m) * (1 + d / 100) * tt
            pad[s0:s1] += 2 * ((ph / (2 * np.pi)) % 1) - 1
    seg += 3.8
pad = lp(pad, 900, 4) * 0.018
env = np.clip((t - BUILD) / (CUT - BUILD), 0, 1) ** 1.6
pad *= env
mus += np.stack([pad, np.roll(pad, 240)])

# drone throughout the music section
drone = (np.sin(2 * np.pi * hz(33) * t) + .5 * np.sin(2 * np.pi * hz(45) * t)) * .05
drone *= np.clip(t / 4, 0, 1) * (0.6 + 0.6 * env)
mus += drone

# reverb: decaying stereo noise IR
L = int(3.2 * SR); it = np.arange(L) / SR
ir = [lp(rng.standard_normal(L), 6000) * np.exp(-it * 2.1) for _ in range(2)]
wet = np.stack([fftconvolve(mus[c], ir[c])[:N] for c in range(2)])
wet /= np.max(np.abs(wet)) + 1e-9
dry = mus / (np.max(np.abs(mus)) + 1e-9)
music = 0.55 * dry + 0.6 * wet

# hard fall into silence before the final sentence (30 ms fade to avoid a click)
gate = np.clip((CUT - t) / 0.03, 0, 1)
music *= gate
music /= np.max(np.abs(music)); music *= 0.7
# one last, distant low note after the final line (normalised on its own so it can't swamp the score)
tail = piano(45, 4, .3); tw = fftconvolve(tail, ir[0])[: len(tail)]
tail = tail / np.max(np.abs(tail)) * .5 + tw / np.max(np.abs(tw)) * .5
i = int(37.2 * SR); n = min(N - i, len(tail))
music[:, i:i + n] += tail[:n] * 0.16 * np.clip((DUR - t[i:i + n]) / 1.2, 0, 1)

# --- ambience: city hum, fridge buzz, car pass, rooftop wind
amb = np.zeros((2, N))
brown = np.cumsum(rng.standard_normal((2, N)), axis=1); brown = hp(brown, 25); brown /= np.max(np.abs(brown))
amb += lp(brown, 300) * .35
buzz = (np.sin(2 * np.pi * 60 * t) * .5 + np.sin(2 * np.pi * 120 * t) * .3) * .012
amb += buzz
car = bp(rng.standard_normal(N), 120, 900)
ce = np.exp(-((t - 9.6) / 1.6) ** 2)
amb[0] += car * ce * .25 * np.clip(1.2 - (t - 8) / 3, .2, 1.2)
amb[1] += car * ce * .25 * np.clip((t - 8) / 3, .2, 1.2)
wind = bp(rng.standard_normal((2, N)), 300, 2500) * (0.5 + 0.5 * np.sin(2 * np.pi * .23 * t))
amb += wind * .12 * np.clip(np.minimum(t - 12.0, 16.6 - t), 0, 1)
amb /= np.max(np.abs(amb)); amb *= .09
amb *= np.where(t > CUT, 0.55, 1.0)                # room tone only under the last line
amb *= np.clip((DUR - t) / 1.0, 0, 1)

for path, x in ((sys.argv[1], music), (sys.argv[2], amb)):
    wavfile.write(path, SR, (x.T * 32767).astype(np.int16))
print("ok")
