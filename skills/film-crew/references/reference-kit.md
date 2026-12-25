# Reference kit

Most faults in the final film start in the reference images. Fix the reference before writing another prompt.

## People
Make one sheet **per person per costume state** (dry coat, wet coat, no coat). Layout, 16:9 on plain white:

| Left | Centre | Right |
|---|---|---|
| Full body, front, face covered by a flat grey oval | Full body, back | Large head-and-shoulders portrait, the only visible face |

`scripts/prep_refs.py` builds this from a front/side/back sheet and a portrait.

**Prompt**
```
Character reference sheet of the exact person in the uploaded photos. One wide image, three equal panels on seamless white, no borders.
Left: full body from the front, arms relaxed, head to shoes visible, the face covered by a plain flat light-grey oval.
Centre: full body from directly behind, same pose and scale.
Right: large head-and-shoulders portrait facing the camera, matching the uploaded portrait exactly, mouth closed. This is the only visible face.
Height [height], natural build unchanged. Do not slim, smooth, beautify or change age.
Identical clothes in all panels: [costume, once, in full].
Soft even studio light, photoreal, sharp focus. No text, no logos, no other people. 16:9.
```

**From phone selfies:** ask for "natural proportions, as if shot on an 85mm lens" to undo wide-angle distortion, and for clear lenses with no reflections if they wear glasses.

**Rules**
- One visible face per image. A second face, even small, can blend in.
- Borrowing a garment from someone else's photo? Crop to the garment.
- Whatever is wrong in the sheet (modern glasses, a watch) returns in every close-up.
- Write the costume once and paste the same words everywhere.
- Name signature features (glasses, a long beard, a full head of hair) in every shot.
- Three-quarter views: define left and right by the frame: "nose pointing toward the left edge of the frame".

**Heights:** separate sheets say nothing about who is taller. Make one line-up still of the whole cast, and in every shared shot write who is taller and by how much ("half a head taller").

## Places
Pick 2 or 3 fixed **anchors** (a neon sign, an arched door, a wall clock) and describe them in the same words every time. Then make four empty plates from one camera height: front, back, left, right.
```
Empty [place], [time and weather], wide shot facing the [front] wall, camera at eye level in the centre. Visible: [anchors on this side]. [Light logic]. No people. [Light style], photoreal, [ratio].
```
Make the front first, then pass it as Image 1: "same room, light and materials as image 1, camera turned 180 degrees".
In a conversation, the shot and the reverse shot use **opposite plates**.

## Props, animals, vehicles
One clean still for each one that returns or matters to the plot. If a prop carries a face or exact words, make it as a still first.

## Storyboard in two passes
1. **Sketches:** a page of pencil panels for composition, eyelines and flow. Change the plan here. `scripts/cut_panels.py` cuts a page into single panels.
2. **Photoreal stills:** one per approved shot, with the references attached. Check faces, clothes, light and direction. The best ones become start frames.
