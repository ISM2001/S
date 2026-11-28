"""Assemble "The Other Me": stills -> slow camera moves + grade + grain, then narration/music/ambience mix.
Usage: python3 render.py WORKDIR OUT.mp4   (WORKDIR holds pick/s1..s8.jpg, vo/t1..t9.wav, music.wav, amb.wav)"""
import subprocess, sys, os
W, OUTP = sys.argv[1], sys.argv[2]
FPS, DUR = 24, 39.0
# shot: (start, end, zoom_from, zoom_to, x_from, x_to, y_from, y_to)  x/y = focus point 0..1
SHOTS = {
 "s1": (0.0,  4.6, 2.00, 2.25, .50, .50, .29, .29),   # push-in on tired eyes
 "s2": (4.6,  7.0, 1.10, 1.12, .44, .56, .45, .45),   # slow lateral drift at the mirror
 "s3": (7.0, 12.4, 1.04, 1.12, .50, .50, .52, .58),   # pre-dawn, drifting down to the hands
 "s4": (12.4, 16.2, 1.18, 1.00, .50, .50, .50, .50),  # pull back: he gets small
 "s5": (16.2, 21.0, 1.00, 1.10, .50, .52, .55, .55),  # push-in on the phone
 "s6": (21.0, 25.0, 1.40, 1.52, .50, .50, .33, .32),  # the revelation: almost still
 "s7": (25.0, 31.5, 1.12, 1.04, .56, .46, .48, .46),  # drift between him and the reflection
 "s8": (31.5, DUR,  1.05, 1.20, .50, .50, .40, .36),  # silence, final line, half-smile
}
GRADE = ("eq=contrast=1.12:brightness=-0.035:saturation=0.62:gamma=0.92,"
         "curves=r='0/0.02 0.5/0.47 1/0.93':g='0/0.02 0.5/0.46 1/0.9':b='0/0.04 0.5/0.45 1/0.86',"
         "colorbalance=rs=-0.03:bs=0.04:rh=0.05:bh=-0.04,vignette=PI/4.2,"
         "noise=alls=8:allf=t,format=yuv420p")
os.makedirs(f"{W}/clips", exist_ok=True)
SKIP = os.environ.get("SKIP_CLIPS") == "1"   # reuse rendered clips, redo only the mix
for s, (a, b, z0, z1, x0, x1, y0, y1) in ([] if SKIP else SHOTS.items()):
    d = b - a; n = round(d * FPS)
    p = f"(on/{n - 1})"
    ease = f"(0.5-0.5*cos(PI*{p}))"                       # ease-in-out: no mechanical starts
    z = f"({z0}+({z1}-{z0})*{ease})"
    x = f"(({x0}+({x1}-{x0})*{ease})*iw-iw/zoom/2)"
    y = f"(({y0}+({y1}-{y0})*{ease})*ih-ih/zoom/2)"
    extra = ""
    if s == "s8":   # the warm bulb flickers once, then fade to black
        extra = (",eq=brightness='if(between(t,2.55,2.63)+between(t,2.71,2.75),-0.09,0)':eval=frame"
                 f",fade=t=out:st={d - 1.3:.2f}:d=1.3")
    if s == "s1": extra = ",fade=t=in:st=0:d=1.0"
    if s == "s7": extra = ",eq=gamma=1.35:brightness=0.03"
    vf = (f"crop=iw:ih*0.955:0:0,scale=2160:3840:flags=lanczos,"
          f"zoompan=z='{z}':x='max(0,min(iw-iw/zoom,{x}))':y='max(0,min(ih-ih/zoom,{y}))':d={n}:s=1080x1920:fps={FPS},"
          f"{GRADE}{extra}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{W}/pick/{s}.jpg", "-vf", vf,
                    "-frames:v", str(n), "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                    f"{W}/clips/{s}.mp4"], check=True)
    print("clip", s, d)
with open(f"{W}/clips/list.txt", "w") as f:
    f.writelines(f"file '{s}.mp4'\n" for s in SHOTS)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W}/clips/list.txt",
                "-c", "copy", f"{W}/video.mp4"], check=True)

# narration placement (seconds) — music cuts to silence at 31.5 before the final line
VO = [1.0, 4.9, 7.4, 13.1, 16.6, 21.4, 25.3, 27.3, 33.6]
ins, chains = [], []
for i, at in enumerate(VO, 1):
    ins += ["-i", f"{W}/vo/t{i}.wav"]
    chains.append(f"[{i}:a]adelay={int(at * 1000)}|{int(at * 1000)},apad=whole_dur={DUR}[v{i}]")
k = len(VO)
fc = ";".join(chains) + ";" + "".join(f"[v{i}]" for i in range(1, k + 1)) + \
     f"amix=inputs={k}:normalize=0,highpass=f=70,lowpass=f=11000,acompressor=threshold=-20dB:ratio=3:attack=5:release=120," \
     f"aecho=0.8:0.35:38|61:0.12|0.07,volume=1.7,asplit=2[vo][sc];" \
     f"[{k + 1}:a]volume=0.42[mu];[mu][sc]sidechaincompress=threshold=0.04:ratio=4:attack=60:release=600[mud];" \
     f"[{k + 2}:a]volume=0.55[am];[vo][mud][am]amix=inputs=3:normalize=0,alimiter=limit=0.89,loudnorm=I=-15:TP=-1.5:LRA=11[aout]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/video.mp4", *ins, "-i", f"{W}/music.wav", "-i", f"{W}/amb.wav",
                "-filter_complex", fc, "-map", "0:v", "-map", "[aout]", "-c:v", "libx264", "-preset", "slow", "-b:v", "12M", "-maxrate", "16M", "-bufsize", "24M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k",
                "-ar", "48000", "-t", str(DUR), "-movflags", "+faststart", OUTP], check=True)
print("done", OUTP)
