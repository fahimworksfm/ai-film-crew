# Lessons from real takes

Faults seen while making AI films in late 2026, and what fixed them. Models change, so treat these as first guesses and test.

| What you see | Usual cause | Fix |
|---|---|---|
| Same wrong detail in every close-up | It's in the reference image | Correct the reference, keep the tag, retake |
| A stranger's face on a poster or screen | Nothing said whose face it is | Name the face and attach it, or ask for text only |
| A character vanishes or a stranger appears | Too many people in one generation | Two faces at most; give each new character a clear first shot |
| Two people start to look alike | A reference with two faces, or two sheets in similar clothes | One face per image; separate the costumes by colour |
| Someone comes out bald | "Bareheaded", or the word "bald" even in "not bald" | "A full head of thick black hair, no hat" |
| Everyone is the same height | Heights given only as numbers | "She is half a head shorter than him", plus a line-up still |
| An empty wide where a crowd should be | A location image overpowered the shot | Attach no location image to crowd wides; describe the place |
| Two speakers look the same way | No eyelines | Give each an edge of the frame; opposite backgrounds |
| Looks into the lens | Not told where to look | "Looks toward the right of the frame, never at the camera" |
| Riders or cars change direction | No geography line | LEFT and RIGHT in every shot; flip in the edit if nothing readable shows |
| Handwriting or signs turn to nonsense | Video models redraw text | Animate a still in the edit with a slow push |
| Glowing eyes | "Firelight in his eyes" | Put the light on the cheek |
| Action feels soft | The model eases in and out | Trim about half a second from both ends of each shot |
| An object moves by itself | Cause not shown | Say who or what moves it, or cut to after |
| Names mispronounced | Spelled normally | Spell the sound; revoice only that line |
| A second language sounds foreign | Wrong neighbouring language | Phonetic spelling, name the accent, exclude the wrong one |
| A steady hum | Generated ambience | Measure it, notch it, or replace the bed |
| Plates come back moody and changed | A stylised image model redesigned them | Use an editing model with the plate attached |
| Shots don't cut together | Same size and angle, or no spare frames | Change size, add an insert, hold the ends |

## Habits that pay
- Log usable seconds for each shot, not a verdict on the whole clip. Half a bad take is often fine.
- Try the free fix first: trim, flip, crop, grade, a cutaway, an off-screen line.
- When a take fails twice in the same way, change the plan, not the adjectives.
- Rebuild one weak shot inside the next setup rather than paying for it alone.
- Write down each new fault and its fix here.
