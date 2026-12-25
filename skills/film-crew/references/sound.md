# Sound

Sound is half the film and the part an AI assistant can't judge by ear. Measure what can be measured, and give the user exact times to listen to.

## Voices
- **Permission first** for any cloned voice. Never put recordings in a public repository.
- A real recording beats a clone. A clone beats a mismatched generated voice.
- **Clone sample:** one to three minutes, one person, dry room, even level, a real range of moods.
- **To replace a voice but keep the performance:** isolate the line, run speech-to-speech with the new voice, and lay it back in sync.
- **For new lines:** record or generate the voice first, so its length sets the shot.
- One line per file, named by shot: `S06_name.mp3`.
- **Direction for friends who aren't actors:** one physical action and one thought. "Stand up. Say it across a river. You're late."

## Build it in layers
1. Dialogue, with levels close together.
2. One continuous bed per place, running under every cut.
3. Effects for what we see, and for what we don't.
4. Music last, and less than you think. Know why it starts and why it stops.
5. Silence, on purpose.

**Music tools:** describe the sound (instruments, tempo, mood, shape), not a living artist's name.

## Targets
- About -14 LUFS integrated and true peak at or below -1 dBTP suit most web video. Check your platform.
- Dialogue roughly 12 dB clear of the score.
- 48 kHz. Check it on a phone, in mono.

## Measure
```
python3 scripts/audio_report.py mix.wav
python3 scripts/audio_report.py mix.wav --lines lines.json --score score.wav --cut cut.json
```
`lines.json`: `[[start, end, "label"], ...]`. `cut.json`: `[{"name": "S01", "start": 0.0}, ...]`. Needs ffmpeg and numpy.
