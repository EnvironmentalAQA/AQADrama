"""A* deep dives for AQA A-level Drama and Theatre (7262): ground plans, lighting angles, Brechtian staging
and annotated Section A / Section B answers."""
import math
from _svg import *


def _seats(xs, ys, step=18):
    """Rows of audience dots filling a rectangle."""
    out = []
    y = ys[0]
    while y <= ys[1]:
        x = xs[0]
        while x <= xs[1]:
            out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{C["grey"]}" fill-opacity=".7"/>')
            x += step
        y += step
    return "".join(out)


def _stage(x, y, w, h, label="STAGE"):
    return box(x, y, w, h, label, "orange", 13, r=4, fo=0.25)


CONFIGS = svg(840, 380,
    # 1 proscenium
    g(_stage(420, 110, 360, 120), line(240, 170, 600, 170, "red", 5, arrow=False), text(420, 190, "proscenium arch: the ‘fourth wall’", 11, weight="700", fill=C["red"]),
      _seats((250, 590), (220, 340)), only="1"),
    # 2 thrust
    g(_stage(420, 70, 360, 70), _stage(420, 170, 200, 130, "THRUST"),
      _seats((230, 300), (130, 330)), _seats((540, 610), (130, 330)), _seats((330, 510), (260, 340)), only="2"),
    # 3 traverse
    g(_stage(420, 190, 560, 90, "TRAVERSE"), _seats((150, 690), (60, 120)), _seats((150, 690), (260, 330)), only="3"),
    # 4 in the round
    g(circle(420, 190, 80, "orange", "IN THE ROUND", 13, fo=0.25),
      *[f'<circle cx="{420 + r * math.cos(a / 18 * 3.14159):.0f}" cy="{190 + r * math.sin(a / 18 * 3.14159):.0f}" r="4" fill="{C["grey"]}" fill-opacity=".7"/>'
        for r in (105, 125, 145) for a in range(36)], only="4"),
    # 5 promenade / immersive
    g(_stage(250, 110, 150, 80, "Scene 1"), _stage(590, 120, 150, 80, "Scene 2"), _stage(420, 280, 170, 80, "Scene 3"),
      path("M300,160 C380,200 460,90 540,150", "grey", 2, arrow=True, dash="6 4"), path("M590,170 C580,240 520,260 500,270", "grey", 2, arrow=True, dash="6 4"),
      _seats((380, 460), (170, 200), 20), text(420, 225, "audience moves with the action", 11, weight="700", fill=C["grey"]), only="5"),
)
CONFIGS_CAPS = [
    "<b>Proscenium arch</b>: audience on one side, framed picture. Suits naturalism (Hedda Gabler's box set) and large scenic effects. Drawback: distance; the ‘fourth wall’ separates actor and audience.",
    "<b>Thrust</b>: audience on three sides. Intimate yet keeps a back wall for scenery or entrances. Actors must ‘open out’ and keep moving so no side loses faces for long.",
    "<b>Traverse</b>: audience on two facing sides. Creates confrontation and lets spectators see each other react. Good for trials, journeys and processions; furniture must be low.",
    "<b>In the round</b>: audience on all sides. Maximum intimacy; minimal set (nothing that blocks sightlines); blocking must rotate constantly. Entrances use vomitories through the audience.",
    "<b>Promenade / immersive</b>: the audience follows the action between spaces (Punchdrunk). Breaks the boundary between actor and spectator; useful for Artaudian or site-specific work. When you write about live theatre, explain how the configuration shaped the <b>actor–audience relationship</b>.",
]


# ---------- Lighting angles (side elevation) ----------
def _beam(x0, y0, x1, y1, col, wdeg=12):
    import math
    ang = math.atan2(y1 - y0, x1 - x0)
    L = math.hypot(x1 - x0, y1 - y0)
    a1, a2 = ang - math.radians(wdeg), ang + math.radians(wdeg)
    p1 = (x0 + L * math.cos(a1), y0 + L * math.sin(a1))
    p2 = (x0 + L * math.cos(a2), y0 + L * math.sin(a2))
    return (f'<path d="M{x0},{y0} L{p1[0]:.0f},{p1[1]:.0f} L{p2[0]:.0f},{p2[1]:.0f} Z" fill="{C[col]}" fill-opacity=".22"/>'
            + f'<rect x="{x0 - 9}" y="{y0 - 7}" width="18" height="14" rx="3" fill="{C[col]}"/>')


ACTOR = (f'<circle cx="420" cy="215" r="13" fill="var(--ink,#333)" fill-opacity=".75"/>'
         f'<rect x="405" y="230" width="30" height="70" rx="8" fill="var(--ink,#333)" fill-opacity=".75"/>')

LIGHTS = svg(840, 360,
    line(60, 300, 780, 300, "ink", 3, arrow=False), text(110, 320, "stage floor", 11, cls="mu"),
    line(60, 40, 780, 40, "grey", 2, dash="4 4", arrow=False), text(110, 28, "lighting rig / flies", 11, cls="mu"),
    text(70, 345, "← upstage", 11, "start", cls="mu"), text(780, 345, "downstage / audience →", 11, "end", cls="mu"),
    g(_beam(700, 60, 430, 240, "gold"), text(700, 90, "FRONT (45°)", 12, weight="700", fill=C["gold"]), only="1 5"),
    g(_beam(420, 50, 420, 290, "blue", 14), text(500, 70, "TOP (straight down)", 12, "start", weight="700", fill=C["blue"]), only="2 5"),
    g(_beam(150, 60, 410, 240, "purple"), text(150, 90, "BACK", 12, weight="700", fill=C["purple"]), only="3 5"),
    g(_beam(250, 260, 410, 250, "red", 9), text(250, 235, "SIDE (boom / shin-buster)", 12, "middle", weight="700", fill=C["red"]), only="4 5"),
    ACTOR,
)
LIGHTS_CAPS = [
    "<b>Front light</b> at about 45°: makes faces visible, but used alone it flattens the actor. In an answer: “a warm front wash (straw gel) kept faces clear for the comic dialogue.”",
    "<b>Top light</b> (straight down): isolates an actor in a pool and casts the eyes into shadow, creating a stark or lonely image, e.g. a prisoner before execution.",
    "<b>Back light</b>: outlines the actor with a halo, separates them from the set and creates silhouettes if front light is removed. Often used for dreamlike or heroic moments.",
    "<b>Side light</b> from booms or low ‘shin-busters’: sculpts the body, much used in dance and physical theatre. Low angles can make faces sinister.",
    "<b>Combine angles</b>: real lighting states mix them, then add <b>colour</b> (gel), <b>intensity</b>, <b>focus</b> (spot or wash), <b>texture</b> (gobo) and <b>timing</b> (snap or 8-second fade). Precise vocabulary plus effect on the audience earns top marks.",
]


# ---------- The chalk circle test ----------
CHALK = svg(840, 300,
    f'<circle cx="420" cy="170" r="70" fill="none" stroke="var(--ink,#555)" stroke-width="4" stroke-dasharray="2 6"/>',
    g(circle(420, 170, 16, "gold", "child", 11, fo=0.6), only="1 2 3"),
    g(circle(545, 170, 16, "gold", "child", 11, fo=0.6), only="4"),
    g(box(200, 170, 140, 50, "Natella|(biological mother)", "red", 12), only="1 2 3"),
    g(box(640, 170, 140, 50, "Grusha|(saved and raised him)", "green", 12), only="1 2 3"),
    g(box(200, 170, 140, 50, "Natella", "red", 12), only="4"),
    g(box(640, 170, 140, 50, "Grusha", "green", 12), only="4"),
    g(line(275, 160, 395, 165, "red", 3), line(565, 160, 445, 165, "green", 3), only="1"),
    g(line(275, 160, 395, 165, "red", 4), text(640, 225, "lets go", 13, weight="700", fill=C["green"]), only="2 3"),
    g(text(640, 245, "(twice)", 12, fill=C["green"]), only="3"),
    g(box(420, 40, 300, 46, "Azdak: the child goes to Grusha", "purple", 14), only="4"),
    g(text(420, 280, "Moral: what there is should go to those who are good for it", 13, weight="700", fill=C["purple"]), only="4"),
)
CHALK_CAPS = [
    "<b>Act 5</b>: Azdak draws a chalk circle and places Michael in it. Whoever pulls him out is the ‘true mother’. Brecht inverts the biblical Solomon story and the Chinese play it is based on.",
    "Natella pulls; Grusha lets go because she cannot hurt the child. Staging idea: freeze the pull mid-tug so the audience can judge the image (<b>gestus</b>).",
    "Azdak repeats the test and Grusha lets go again. The repetition is <b>Verfremdung</b>: the outcome is known, so the audience watches <i>how</i> and <i>why</i>, not <i>what</i>.",
    "The child is given to Grusha. The Singer's closing words, that things should belong to those who are good for them, link the story back to the Prologue's valley dispute: a Marxist moral about ownership.",
]


DEEP = [
    dict(topic="stagecraft", title="Stage configurations and practitioners",
         intro="The same scene plays differently in each space. Step through the ground plans, then use the table to name a practitioner's methods precisely.",
         blocks=[
             ("anim", "Five stage configurations (ground plans)", CONFIGS, CONFIGS_CAPS),
             ("table", ["Practitioner", "Aim", "Key methods", "Use it to analyse"], [
                 ["Stanislavski", "Truthful, psychologically real acting", "Given circumstances, objectives and super-objective, emotion memory, the ‘magic if’", "Naturalistic plays such as Hedda Gabler"],
                 ["Brecht", "Make the audience think and judge", "Verfremdung, gestus, direct address, placards, song, multi-roling, visible lighting", "The Caucasian Chalk Circle; political theatre"],
                 ["Artaud", "Assault the senses (Theatre of Cruelty)", "Scream, ritual, non-verbal sound, extreme light, audience surrounded", "Immersive or shocking moments"],
                 ["Berkoff", "Total theatre", "Exaggerated physicality, ensemble, mime, stylised voice", "Metamorphosis"],
                 ["Frantic Assembly", "Physical storytelling", "Chair duets, round-by-through, lifts, music-driven movement", "Contemporary devised work"],
             ]),
         ]),
    dict(topic="live-lighting-sound", title="Lighting angles and how to write about them",
         intro="The live theatre question rewards <b>precise technical vocabulary linked to effect</b>. Start with where the light comes from.",
         blocks=[
             ("anim", "Lighting angles (side view)", LIGHTS, LIGHTS_CAPS),
             ("table", ["Weak description", "A* description"], [
                 ["“The lighting was blue and sad.”", "“A slow 10-second cross-fade to a cold steel-blue top light isolated her centre stage, while the surrounding warm wash faded out, making her look abandoned.”"],
                 ["“There were loud sound effects.”", "“A low sub-bass drone built under the dialogue through the scene, then cut to silence at the gunshot, so the sudden quiet felt more shocking than the noise.”"],
                 ["“The lights changed for the flashback.”", "“A snap to a gobo of window bars in amber, with haze, signalled memory and entrapment at once.”"],
             ]),
             ("tip", "Use the structure <b>Moment → Technical detail → Effect on the audience → Evaluation</b> for every point."),
         ]),
    dict(topic="chalk-circle", title="Staging the chalk circle test",
         intro="Brecht wants the audience to <b>judge</b>, not just feel. Step through the climax and see how each moment can be staged with epic techniques.",
         blocks=[
             ("anim", "The chalk circle test (Act 5)", CHALK, CHALK_CAPS),
             ("table", ["Epic technique", "Moment in the play", "Effect intended"], [
                 ["The Singer narrates and comments", "Grusha's thoughts at the bridge are sung, not spoken", "Distances us from her emotion so we assess her choice"],
                 ["Half-masks for the ruling class", "The Governor's wife Natella, the Fat Prince", "Shows class as a social role, rigid and grotesque"],
                 ["Gestus", "Grusha's hesitation before picking up Michael", "A single physical image sums up a social attitude (goodness as costly)"],
                 ["Visible staging and bright white light", "Throughout", "Reminds the audience they are in a theatre"],
             ]),
             ("model", "As a director, explain how you would stage the chalk circle test to create a Brechtian response in the audience. (Planning points)", 25, [
                 "Context linked to staging: written 1944 in American exile; Marxist moral on ownership; Prologue in Soviet Georgia.",
                 "Specific blocking: circle drawn in chalk downstage centre; Natella and Grusha either side; freeze the first pull as a tableau.",
                 "Voice and gestus: Natella's sharp, possessive commands vs Grusha's silence; Azdak's casual, comic delivery undercutting legal ceremony.",
                 "Verfremdung: the Singer announces the outcome or a placard reads the verdict before it happens, so attention shifts to <i>why</i>.",
                 "Design: bright, unchanging white light; half-mask for Natella; visible stagehands.",
                 "Audience effect explained throughout: we are asked to judge who deserves the child, linking to the Prologue's valley.",
             ], "Section A rewards practical, specific ideas tied to context and the dramatist's intentions across the extract."),
         ]),
    dict(topic="hedda", title="Performing Hedda: an annotated Section A answer",
         intro="Section A answers must be <b>practical</b> (voice, movement, space, design) and <b>contextual</b>. Here is how a top answer develops one moment.",
         blocks=[
             ("essay", "As a performer, explain how you would play Hedda in two sections of the play to show her frustration with her life. (One section developed)", [
                 ("At the end of Act 3, alone with Løvborg's manuscript, I would play Hedda's burning of it as cold, controlled ritual rather than hysteria. I would kneel at the stove downstage left, feeding the pages in one at a time, so that the act becomes deliberate and the audience recognises her need to control another person's fate.", "Precise space (stove position), movement and tempo, tied to a clear interpretation."),
                 ("My voice would drop to a near-whisper on the line about burning Thea's ‘child’ (the wording differs between translations), with a sudden smile at the final phrase. The contrast between whisper and smile would unsettle the audience: the cruelty is pleasurable for her.", "Vocal detail with a specific line, and the intended audience response."),
                 ("This reflects Ibsen's 1890 context: a General's daughter married to a dull academic for security, Hedda has no outlet for her will except destruction. Her manuscript-burning is the act of a woman denied any creative or public role, which I would show by glancing at the General's portrait upstage before the first page burns.", "Context woven into a performance choice, not a separate paragraph."),
             ], "Top-band answers make every choice practical, precise and justified by the play's context and Ibsen's intentions."),
             ("pitfalls", ["Describing what Hedda feels without saying how you would show it.", "Generic ideas (‘I would look angry’).", "Context written as a history lesson with no link to staging."]),
         ]),
    dict(topic="our-countrys-good", title="Section B: three roles, one extract",
         intro="Section B prints an extract and asks three 10-mark questions: <b>director</b>, <b>performer</b> and <b>designer</b>. Each needs specific line references and links to the whole play.",
         blocks=[
             ("flow", ["Read the extract; mark key lines by number", "Director: blocking, proxemics, pace, actor–audience relationship", "Performer: voice, movement, gesture, facial expression for one role", "Designer: set, costume, lighting or sound, with technical detail", "Every point: line reference → choice → effect → link to the play's meaning"]),
             ("model", "As a designer, explain how you would use costume to present the convicts in Act 1 Scene 1 (the convict ship). (Planning points)", 10, [
                 "Context: 1787–88 transportation; convicts in the hold for months; Wertenbaker's 1988 interest in prison and education.",
                 "Rags in sun-faded greys and browns, stained and torn; bare feet; ankle irons with visible chafing make-up.",
                 "Doubling: officers' red coats hang on a visible rail so actors can switch, highlighting that class is a costume, a theme of the play.",
                 "Sideway's flogging: torn shirt with blood make-up on a quick-release section, revealed on Ralph's count of lashes.",
                 "Effect: the audience sees dehumanisation, which later contrasts with the costumes of The Recruiting Officer and the convicts' growing dignity.",
             ], "Each 10-mark answer needs precise, practical detail and line references; avoid repeating the same idea across roles."),
         ]),
]
