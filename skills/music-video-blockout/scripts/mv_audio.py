# Song -> vocal stem, word times, per-frame mouth cues, vocal loudness, beat grid. No paid services.
#   pip install sherpa-onnx soundfile librosa numpy
#   models (GitHub releases of k2-fsa/sherpa-onnx):
#     source-separation-models/sherpa-onnx-spleeter-2stems-fp16.tar.bz2
#     asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8.tar.bz2
#   python -I mv_audio.py song.mp3 MODELS_DIR OUT_DIR [fps]
import sys, os, re, json, subprocess, numpy as np, soundfile as sf, librosa, sherpa_onnx
song, M, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
FPS = int(sys.argv[4]) if len(sys.argv) > 4 else 30
os.makedirs(OUT, exist_ok=True)
wav = os.path.join(OUT, 'song.wav')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', song, '-ar', '44100', '-ac', '2', wav], check=True)
# 1. vocal stem
sp = M + '/sherpa-onnx-spleeter-2stems-fp16/'
sep = sherpa_onnx.OfflineSourceSeparation(sherpa_onnx.OfflineSourceSeparationConfig(model=sherpa_onnx.OfflineSourceSeparationModelConfig(
    spleeter=sherpa_onnx.OfflineSourceSeparationSpleeterModelConfig(vocals=sp + 'vocals.fp16.onnx', accompaniment=sp + 'accompaniment.fp16.onnx'), num_threads=4)))
x, sr = sf.read(wav, dtype='float32', always_2d=True)
res = sep.process(sample_rate=sr, samples=np.ascontiguousarray(x.T))
sf.write(os.path.join(OUT, 'vocals.wav'), np.array(res.stems[0].data).T, res.sample_rate)
sf.write(os.path.join(OUT, 'accomp.wav'), np.array(res.stems[1].data).T, res.sample_rate)
# 2. word times (parakeet on the vocal, cut at silences)
pk = M + '/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=pk + 'encoder.int8.onnx', decoder=pk + 'decoder.int8.onnx', joiner=pk + 'joiner.int8.onnx', tokens=pk + 'tokens.txt', model_type='nemo_transducer', num_threads=4)
v, _ = librosa.load(os.path.join(OUT, 'vocals.wav'), sr=16000)
hop = 160
db = 20 * np.log10(librosa.feature.rms(y=v, frame_length=800, hop_length=hop)[0] + 1e-6)
act = db > np.percentile(db, 90) - 30
segs, st = [], None
for i, a in enumerate(act):
    if a and st is None: st = i
    if not a and st is not None: segs.append([st, i]); st = None
if st is not None: segs.append([st, len(act)])
merged = []
for s, e in segs:
    if merged and (s - merged[-1][1]) * hop / 16000 < 0.35 and (e - merged[-1][0]) * hop / 16000 < 12: merged[-1][1] = e
    else: merged.append([s, e])
words, lines = [], []
for s, e in merged:
    if (e - s) * hop / 16000 < 0.25: continue
    a, b = max(0, s * hop - 2400), min(len(v), e * hop + 2400)
    stt = rec.create_stream(); stt.accept_waveform(16000, v[a:b]); rec.decode_stream(stt)
    r, cur = stt.result, None
    for t, tt in zip(r.tokens, r.timestamps):
        if t.startswith(' ') or cur is None:
            if cur: words.append(cur)
            cur = {'w': t.strip(), 's': round(a / 16000 + tt, 2)}
        else: cur['w'] += t
    if cur: words.append(cur)
    lines.append({'s': round(a / 16000, 2), 'e': round(b / 16000, 2), 'text': r.text})
json.dump({'words': words, 'lines': lines}, open(os.path.join(OUT, 'words.json'), 'w'), indent=0)
# 3. mouth cues: openness from vocal loudness, shape from the sung word's vowels (or the voice's brightness)
y, sr = librosa.load(os.path.join(OUT, 'vocals.wav'), sr=22050)
hop = sr // FPS
N = int(np.ceil(len(y) / hop))
d = 20 * np.log10(librosa.feature.rms(y=y, frame_length=2048, hop_length=hop)[0][:N] + 1e-6)
env = np.clip((d - np.percentile(d, 40)) / (np.percentile(d, 99) - np.percentile(d, 40)), 0, 1)
sm = np.zeros_like(env)
for i, e in enumerate(env):
    p = sm[i - 1] if i else 0
    sm[i] = p + (e - p) * (0.75 if e > p else 0.45)
S = np.abs(librosa.stft(y, n_fft=2048, hop_length=hop))[:, :N]
fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
band = (fr > 250) & (fr < 3500)
cent = (S[band] * fr[band, None]).sum(0) / (S[band].sum(0) + 1e-9)
c_lo, c_hi = np.percentile(cent[sm > 0.3], [25, 75])
starts = [w['s'] for w in words]
shape_of = lambda c: 'closed' if c in 'mbp' else 'fv' if c in 'fv' else 'oo' if c in 'ouw' else 'wide' if c in 'eiy' else 'open' if c == 'a' else 'l' if c == 'l' else None
frames = []
for i in range(N):
    t, o = i / FPS, float(sm[i])
    if o < 0.12: frames.append(['rest', 0]); continue
    shape = None
    k = int(np.searchsorted(starts, t, side='right')) - 1
    if k >= 0:
        w = words[k]; nxt = words[k + 1]['s'] if k + 1 < len(words) else w['s'] + 1
        dur = min(nxt - w['s'], 1.4)
        if t - w['s'] < dur:
            letters = re.sub('[^a-z]', '', w['w'].lower()) or 'a'
            if letters[0] in 'mbpfv' and t - w['s'] < 0.07: shape = shape_of(letters[0])
            else:
                vow = [c for c in letters if c in 'aeiouy'] or ['a']
                shape = shape_of(vow[min(len(vow) - 1, int((t - w['s']) / dur * len(vow) * 1.15))])
    if shape is None: shape = 'oo' if cent[i] < c_lo else 'wide' if cent[i] > c_hi else 'open'
    frames.append([shape, 0.2 if shape in ('closed', 'fv') else round(min(1, 0.25 + o * 0.85), 3)])
json.dump({'fps': FPS, 'from_frame': 0, 'frames': frames}, open(os.path.join(OUT, 'mouth_cues.json'), 'w'), separators=(',', ':'))
json.dump({'fps': FPS, 'env': [round(float(e), 3) for e in sm]}, open(os.path.join(OUT, 'vocal_env.json'), 'w'), separators=(',', ':'))
# 4. beats and onsets (cuts, bounces, fireworks land on these)
m, _ = librosa.load(wav, sr=22050)
tempo, beats = librosa.beat.beat_track(y=m, sr=22050, hop_length=512)
on = librosa.onset.onset_strength(y=m, sr=22050, hop_length=hop)[:N]
on = on / np.percentile(on, 99)
json.dump({'tempo': float(np.atleast_1d(tempo)[0]), 'beats': [round(float(b), 3) for b in librosa.frames_to_time(beats, sr=22050, hop_length=512)], 'onset': [round(float(min(1, q)), 3) for q in on]}, open(os.path.join(OUT, 'beats.json'), 'w'), separators=(',', ':'))
L = librosa.feature.rms(y=m, frame_length=22050 * 2, hop_length=22050 * 2)[0]
print('tempo', tempo, '| loudness per 2 s:', ' '.join(f'{i*2}:{20*np.log10(q):.0f}' for i, q in enumerate(L)))
for ln in lines: print(f"{ln['s']:7.2f}-{ln['e']:7.2f} {ln['text']}")
