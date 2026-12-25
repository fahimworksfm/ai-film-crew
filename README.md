# AI Film Crew

A film crew for [Claude Code](https://claude.com/claude-code). You direct. It helps you write, plan, prompt, check and finish films made with AI image, video and voice tools.

It came out of making a real AI series: the prompts that failed, the faces that drifted, and what fixed them.

## What's inside
- **One director skill** that takes a film from idea to final mix, in order.
- **Twelve specialist agents** who review the work with fresh eyes.
- **Guides** for story, references, scene planning, video prompts, light, editing and sound, plus a table of common faults and fixes.
- **Templates** for your playbook, series bible, shot list and dailies.
- **Small scripts** to prepare character references, cut up storyboards and measure sound.

| Before the shoot | After the shoot | Sound |
|---|---|---|
| story-critic | take-inspector | voice-coach |
| cinematography-critic | | language-coach |
| continuity-supervisor | | speech-director |
| first-time-viewer | | sound-engineer |
| devils-advocate | | audiophile |
| prompt-technician | | |

It writes prompts; you run them in the tools you like. It includes no video model, account or credits.

## Install
Clone the repository, then start Claude Code in your own film's folder with the plugin loaded:

```bash
git clone https://github.com/fahimworksfm/ai-film-crew.git ~/ai-film-crew
```

```bash
claude --plugin-dir ~/ai-film-crew
```

To have it in every project, copy the skill and agents into your own Claude folder. This replaces files with the same names:

```bash
mkdir -p ~/.claude/skills ~/.claude/agents && cp -R ~/ai-film-crew/skills/film-crew ~/.claude/skills/ && cp ~/ai-film-crew/agents/*.md ~/.claude/agents/
```

The scripts are optional. They need Python 3.9 or newer, and the sound script also needs ffmpeg:

```bash
python3 -m pip install -r ~/ai-film-crew/skills/film-crew/scripts/requirements.txt
```

## Start
Ask in plain words:

- "Make me a playbook for a new short film."
- "Give me five ideas for a 30-second scene with two people and one room."
- "Turn this scene into a shot list and prompts."
- "Have the story critic and a first-time viewer read this script."
- "Inspect these takes and tell me what's usable."

**First film?** Two people, one place, 30 seconds. Test one shot before making the rest.

## Real people
- Get permission before using anyone's face or voice, and tell them where it will be shown.
- Never use this to deceive, impersonate or humiliate anyone.
- Keep photos and voice recordings out of public repositories. `.gitignore` blocks the common file types here, but check before you push.
- Label AI-made work where your platform or local law asks for it.

## Limits
- Claude can look at frames, but it can't hear. The sound agents measure and read; the final ear is yours.
- Agents use tokens. One or two are enough for a small scene.
- Video tools change quickly. Treat the fixes as good first guesses.

## Contribute
The most useful contribution is a fault you hit, its cause and what fixed it. Add a row to `skills/film-crew/references/lessons.md`. Please don't include anyone's face, voice or private details.

## Licence
[MIT](LICENSE)
