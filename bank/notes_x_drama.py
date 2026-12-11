"""Fuller exam-focused notes for every 7262 topic: what the level descriptors reward, key moments to build answers around,
practical ideas in director / performer / designer terms, extra terms and where marks are lost.  Summaries are in our own
words – no play text is reproduced.  These extend notes.py (build.py appends sections, keys and mistakes)."""
from gen.model import Note, M


def N(topic, sections, keys=(), mistakes=()):
    return Note(topic, sections, keys=list(keys), mistakes=list(mistakes))


A_MARKS = ("Writing for the top level (Section A, 25 marks)", [
    "The top level rewards a **coherent interpretation** carried through the whole answer, practical ideas that are **precise and creative**, and context that "
    "**shapes** the choices rather than being added as a paragraph of history.",
    "Choose sections that are genuinely separate and that let you show change or contrast; name each one precisely (who is on stage, what happens).",
    "For each idea give the method (what the audience sees and hears), the moment (the line or action it happens on) and the intended effect.",
    "End each section by linking back to your interpretation of the play as a whole."])
B_MARKS = ("Writing for the top level (Section B, 3 × 10 marks)", [
    "Each 10-mark answer is marked on how precise, practical and justified the ideas are for **this extract**, and whether they fit the play as a whole and its context.",
    "Quote or point to specific lines (by line number in the exam) – an idea attached to no moment cannot reach the top level.",
    "Keep the three answers distinct: the director shapes relationships and stage pictures; the performer uses voice and body for one role; the designer works in one or two design elements.",
    "Two or three well-developed ideas beat a long list of undeveloped ones."])

NOTES = [
    N("antigone", [A_MARKS,
        ("Key moments to build answers around", [
            "The opening dawn scene: Antigone tells Ismene she will bury Polynices – sisterly conflict and the first sign of defiance.",
            "The Sentry’s two entrances: comic fear in the first, the arrest of Antigone in the second.",
            "Antigone faces Creon: divine law against the law of the city; a sustained confrontation of status.",
            "Haemon and Creon: reasoned pleading that turns into a breakdown between father and son.",
            "Antigone’s final lament before she is led away, and Tiresias’s warning to Creon.",
            "The final messenger speech and Creon’s return carrying Haemon’s body: his anagnorisis."]),
        ("Practical ideas that work", [
            "Chorus as one body or as individuals: unison speech for authority, fragmented lines for fear; formation around or away from Creon to show shifting support.",
            "Status through levels: Creon on a raised platform early, brought down to floor level by the end.",
            "Design contrast between the city (hard stone, cold white light) and the burial ground (earth, warm low light, dust)."])],
      [("Stichomythia", "Rapid alternating single lines between two characters, used in Greek tragedy for confrontation"),
       ("Messenger speech", "A long narrated account of off-stage violence"), ("Kommos", "A lament sung between a character and the Chorus")],
      ["Writing about the gods and fate without any practical staging idea.", "Staging the Chorus as static narrators rather than a responsive group.",
       "Choosing two sections that are back-to-back so no development can be shown."]),
    N("much-ado", [A_MARKS,
        ("Key moments to build answers around", [
            "The opening ‘merry war’ exchanges between Beatrice and Benedick on the soldiers’ return.",
            "The masked ball: mistaken identities, Benedick insulted by the masked Beatrice, Claudio’s jealousy.",
            "The two gulling scenes: Benedick hiding in the orchard, then Beatrice overhearing Hero and Ursula.",
            "The church scene: Claudio rejects Hero, the shift from comedy to near-tragedy, ‘Kill Claudio’.",
            "Dogberry and the Watch: malapropisms and the accidental discovery of Don John’s plot.",
            "The final unmasking of Hero and the double wedding."]),
        ("Practical ideas that work", [
            "Gulling scenes: comic business with hiding places (hedges, deckchairs, a fountain), timing of reactions to the audience.",
            "Church scene: proxemics that isolate Hero centre stage; a sudden change in lighting and pace from the comedy before.",
            "Settings: Elizabethan Messina, or an updated post-war setting that keeps the honour code clear."])],
      [("Gulling", "A trick played on a character, here to make Beatrice and Benedick fall in love"),
       ("Malapropism", "Using the wrong word that sounds like the right one, as Dogberry does"), ("Prose and verse", "Beatrice and Benedick speak mostly in prose; Claudio and Hero more often in verse")],
      ["Treating the church scene as comedy.", "Ignoring the honour code that makes Claudio’s rejection of Hero so serious.",
       "Describing costume or set as ‘Elizabethan’ without any detail of fabric, colour or style."]),
    N("servant", [A_MARKS,
        ("Key moments to build answers around", [
            "Truffaldino’s first direct address to the audience about his empty stomach.",
            "The letter-opening scene: Truffaldino opens and reseals Beatrice’s letter with bread.",
            "The dinner scene: Truffaldino serves both masters at once and steals food between courses – the play’s set-piece lazzo.",
            "The trunks mix-up that makes Florindo and Beatrice each believe the other is dead.",
            "The final revelations and Truffaldino’s own engagement to Smeraldina."]),
        ("Practical ideas that work", [
            "Commedia stock physicality: Pantalone’s hunched, miserly walk; the Dottore’s pompous gestures; Truffaldino’s acrobatic, constantly hungry energy.",
            "Direct address and audience involvement – Truffaldino may bring an audience member on stage, as many productions do.",
            "Design: half-masks for the old men, a bright painted-flat Venice, or Lee Hall’s colloquial tone matched with a modern setting."])],
      [("Lazzi", "Rehearsed comic routines or bits of business in commedia dell’arte"),
       ("Innamorati", "The young lovers in commedia"), ("Zanni", "Servant characters such as Arlecchino / Truffaldino")],
      ["Listing commedia features without applying them to a moment.", "Forgetting the 18th-century Venetian context and Goldoni’s reform of commedia.",
       "Ignoring timing – comedy marks depend on pace, pause and rhythm."]),
    N("hedda", [A_MARKS,
        ("Key moments to build answers around", [
            "The opening: Aunt Juju’s hat, which Hedda pretends to mistake for the maid’s – her cruelty and boredom.",
            "Hedda and Thea: Hedda draws out the story of Thea leaving her husband for Løvborg.",
            "Hedda and Løvborg alone over the photograph album – their past and her power over him.",
            "Hedda gives Løvborg one of General Gabler’s pistols, then burns the manuscript in the stove.",
            "Brack reveals the truth of Løvborg’s death and his power to expose Hedda; the final pistol shot off stage."]),
        ("Practical ideas that work", [
            "Naturalistic box set that becomes a trap: the portrait of General Gabler, the stove, the piano, the inner room.",
            "Lighting through the play’s autumn: daylight in Act One, evening and lamplight later, fire glow when the manuscript burns.",
            "Performer: Hedda’s stillness and control broken by sudden outbursts; costume that marks her as the General’s daughter among a middle-class family."])],
      [("Naturalism", "A style aiming at a detailed illusion of real life (box set, everyday speech)"),
       ("Subtext", "The meaning beneath the spoken lines"), ("Symbol", "An object carrying wider meaning – the pistols, the manuscript, the portrait")],
      ["Playing Hedda as simply evil rather than trapped by her society.", "Mentioning the pistols without saying how they are staged at a specific moment.",
       "Context limited to ‘women had no rights’ with no link to a practical choice."]),
    N("chalk-circle", [A_MARKS,
        ("Key moments to build answers around", [
            "The Prologue: the two collective farms argue over the valley, setting up the parable.",
            "The Easter Sunday revolution: the Governor’s wife flees with dresses but leaves her child.",
            "Grusha’s journey to the Northern Mountains, including the rotten bridge over the glacier.",
            "Azdak’s rise as judge and his trials that favour the poor.",
            "The chalk circle test: Grusha will not pull Michael, so Azdak gives him to her."]),
        ("Practical ideas that work", [
            "The Singer as narrator, visible on stage with musicians, stopping and commenting on the action.",
            "Half-masks for the rich, bare faces for the poor; placards or projections announcing scenes.",
            "Gestus: a single gesture that shows a social attitude, e.g. Grusha’s hesitation before picking up the child."])],
      [("Verfremdungseffekt", "Making the familiar strange so the audience thinks critically"),
       ("Gestus", "A gesture or attitude that shows the social relationship behind an action"), ("Parable", "A story told to teach a moral or political lesson")],
      ["Calling every choice ‘Brechtian’ without explaining the intended thinking it provokes.", "Omitting the Prologue’s framing message about who should own what.",
       "Playing Grusha for pure sympathy and forgetting Brecht’s aim to make the audience judge."]),
    N("anarchist", [A_MARKS,
        ("Key moments to build answers around", [
            "The Maniac’s interrogation by Bertozzo and his escape into the Superintendent’s office.",
            "The Maniac impersonates a judge and makes the police re-enact the ‘fall’ from the window.",
            "The arrival of the journalist Feletti and the Maniac’s rapid changes of disguise.",
            "The bomb and the ending – Fo offers alternative endings that challenge the audience."]),
        ("Practical ideas that work", [
            "Farce timing: doors, chases, rapid disguise changes; the Maniac’s false limbs and eye patch.",
            "Direct address and topical updating – productions often insert current political references.",
            "A set dominated by the open fourth-floor window to keep the central death present."])],
      [("Farce", "Comedy of fast action, absurd situations and physical business"),
       ("Giullare", "A medieval travelling jester, a model for Fo’s performer"), ("Political satire", "Comedy used to attack those in power")],
      ["Forgetting the real case of Giuseppe Pinelli and Piazza Fontana.", "Physical comedy described without a moment or a purpose.",
       "Treating the play as only funny and missing its anger."]),
    N("jerusalem", [A_MARKS,
        ("Key moments to build answers around", [
            "The Prologue: Phaedra sings ‘Jerusalem’ before the rave noise breaks in.",
            "Council officers serve the eviction notice on Johnny’s caravan.",
            "Johnny’s tall tales – meeting the giant who built Stonehenge.",
            "Johnny with his son Marky and ex-partner Dawn: a glimpse of who he might have been.",
            "The beating by Troy and Johnny’s final drumbeat calling on the giants."]),
        ("Practical ideas that work", [
            "Naturalistic woodland with a real caravan, mud and trees; light moving from morning to night across St George’s Day.",
            "Performer playing Johnny: charisma and physical bravado against moments of stillness and pain.",
            "Sound: the distant fair, rave music, and the final drum that blends myth into reality."])],
      [("State-of-the-nation play", "A play examining the condition of contemporary society"),
       ("Myth", "Johnny’s stories link him to giants, druids and English folklore")],
      ["Narrating Johnny’s stories instead of saying how they are performed.", "Ignoring the rural class context and the New Estate.",
       "Underplaying the violence and loss at the end."]),
    N("yerma", [B_MARKS,
        ("Using context in Section B answers", [
            "Rural 1930s Andalusia: honour, gossip and Catholic expectations of motherhood shape every choice Yerma makes.",
            "Lorca’s poetic style – songs, the washerwomen’s chorus, the pilgrimage – invites stylised staging alongside naturalism.",
            "Show context through practical detail: whitewashed walls, black mourning dress, the closed door of the house."]),
        ("Ideas for the three roles", [
            "Director: proxemics between Yerma and Juan that show a marriage without touch; Victor placed at a distance she cannot cross.",
            "Performer: Yerma’s lyrical voice turning harsh; restless pacing or stillness at the window.",
            "Designer: lighting that moves from bright fields to dark interiors; costume that confines (high collars, aprons)."])],
      [("Duende", "Lorca’s term for dark, passionate artistic energy"), ("Honour code", "The social rules that make reputation more important than happiness")],
      ["Using a general Spanish setting with no link to honour or motherhood.", "Writing the same idea in all three answers."]),
    N("glass-menagerie", [B_MARKS,
        ("Using context in Section B answers", [
            "Memory play: Tom narrates from the present, so lighting and music can be dreamlike rather than realistic.",
            "1937 St Louis in the Depression: the cramped apartment and fire escape; Amanda’s memories of Blue Mountain gentility.",
            "Williams’s ‘plastic theatre’: screen legends, music and lighting used expressively."]),
        ("Ideas for the three roles", [
            "Director: Tom on the fire escape addressing the audience; the dinner table as a battleground.",
            "Performer: Laura’s limp and shyness; Amanda’s Southern charm masking desperation.",
            "Designer: the glass unicorn lit as a focal point; dim, dusty light; candles when the electricity is cut off."])],
      [("Memory play", "A play shaped by a narrator’s memory rather than strict realism"), ("Plastic theatre", "Williams’s idea of expressive staging using light, music and images")],
      ["Staging the play as straightforward naturalism and ignoring Tom’s narration.", "Mentioning the unicorn without linking it to Laura."]),
    N("metamorphosis", [B_MARKS,
        ("Using context in Section B answers", [
            "Berkoff’s total theatre: mime, stylised ensemble movement, exaggerated voices and a bare stage with a metal cage frame.",
            "Kafka’s Prague: the family’s dependence on Gregor’s wage and their relief when he dies.",
            "Physical transformation is shown through the actor’s body, not costume or make-up."]),
        ("Ideas for the three roles", [
            "Director: the family moving in mechanical unison; Gregor isolated inside the frame.",
            "Performer: Gregor’s insect physicality – contorted limbs, clicking sounds, slow climbing of the frame.",
            "Designer: harsh white or sickly green light; percussive sound marking Gregor’s movement."])],
      [("Total theatre", "Berkoff’s blend of mime, movement, voice and music"), ("Ensemble", "A group performing as a unified whole")],
      ["Putting Gregor in an insect costume, against Berkoff’s style.", "Ignoring the family’s financial motives."]),
    N("our-countrys-good", [B_MARKS,
        ("Using context in Section B answers", [
            "The 1788–89 penal colony at Sydney Cove: flogging, hanging and hunger; officers divided over whether theatre can reform convicts.",
            "Doubling: actors play both officers and convicts, highlighting class and power.",
            "Written in 1988 during debates about British prisons – the play argues for the humanising power of theatre."]),
        ("Ideas for the three roles", [
            "Director: rehearsal scenes staged in the round of the convicts, with officers watching from above.",
            "Performer: Liz Morden’s silence and toughness, then her decision to speak.",
            "Designer: ragged convict costume contrasted with red officers’ coats; harsh sun and the Aboriginal Australian’s isolated light."])],
      [("Doubling", "One actor playing more than one role"), ("Meta-theatre", "Theatre about theatre – here, the convicts rehearsing The Recruiting Officer")],
      ["Ignoring the play-within-a-play structure.", "Writing about convicts in general with no reference to the extract’s moment."]),
    N("cloud-nine", [B_MARKS,
        ("Using context in Section B answers", [
            "Act One: Victorian colonial Africa; Betty is played by a man and Joshua by a white actor to show how they see themselves through Clive’s eyes.",
            "Act Two: London in 1979 – but only 25 years later for the characters; roles become freer.",
            "Joint Stock’s workshop process and Churchill’s interest in gender and sexuality."]),
        ("Ideas for the three roles", [
            "Director: Clive’s patriarchal stage pictures in Act One, broken apart in Act Two.",
            "Performer: playing a role across gender – Betty’s delicacy as constructed rather than mocked.",
            "Designer: Victorian costume and a Union Jack in Act One; a 1970s park in Act Two."])],
      [("Cross-casting", "Casting an actor of a different gender or race from the character"), ("Joint Stock", "The company that developed Cloud Nine through workshops")],
      ["Treating cross-casting as a joke rather than a political point.", "Forgetting the time shift between the acts."]),
    N("bronte", [B_MARKS,
        ("Using context in Section B answers", [
            "The Haworth parsonage in the 1840s: Victorian expectations of women, pseudonymous publishing as Currer, Ellis and Acton Bell.",
            "Shared Experience’s physical style: the sisters’ fictional characters (Cathy, Heathcliff, Bertha, Rochester) appear and move around them.",
            "Branwell’s decline and the father, Patrick, as figures of male failure and authority."]),
        ("Ideas for the three roles", [
            "Director: fictional characters appear from the shadows and mirror the sisters’ inner lives.",
            "Performer: Emily’s wildness and physical freedom against Charlotte’s ambition and control.",
            "Designer: a cramped parsonage interior opening onto the moors; candlelight and wind."])],
      [("Physical theatre", "Theatre led by movement and the body"), ("Pseudonym", "A false name, used by the sisters to publish")],
      ["Ignoring the fictional characters on stage.", "Treating the sisters as one personality."]),
    N("three-sisters", [B_MARKS,
        ("Using context in Section B answers", [
            "Owerri during the Nigerian Civil War (1967–70) and Biafra: war, hunger and the longing to return to Lagos.",
            "Ellams’s reworking of Chekhov: the Igbo family, music, proverbs and the colonial legacy.",
            "The sense of time passing across the acts as the war closes in."]),
        ("Ideas for the three roles", [
            "Director: a family home that is gradually stripped bare across the play.",
            "Performer: Lolo’s weariness, Nne Chukwu’s frustration in her marriage, Udo’s youthful hope fading.",
            "Designer: the sound of distant shelling; warm domestic light turning cold."])],
      [("Adaptation", "A new version of an earlier play for a different time and place"), ("Biafra", "The state that tried to secede from Nigeria in 1967")],
      ["Writing about Chekhov’s original Russia instead of Ellams’s Nigeria.", "No reference to the war context."]),
    N("the-convert", [B_MARKS,
        ("Using context in Section B answers", [
            "1895–97 colonial Rhodesia and the First Chimurenga uprising against British rule.",
            "Missionary Christianity, language and names: Jekesai renamed Ester; Chilford’s rigid English.",
            "Clash of cultures inside one house, with violence arriving from outside."]),
        ("Ideas for the three roles", [
            "Director: the crucifix and the threshold of Chilford’s house as dividing lines between worlds.",
            "Performer: Jekesai/Ester’s changing voice and posture as she adopts Catholicism.",
            "Designer: European furniture in an African setting; the change of Ester’s costume from traditional dress to a high-necked Victorian dress."])],
      [("First Chimurenga", "The 1896–97 uprisings of the Ndebele and Shona against colonial rule")],
      ["Ignoring the role of language and names.", "Presenting Chilford as a simple villain."]),
    N("live-performance", [
        ("Writing for the top level (Section C, 25 marks)", [
            "Section C is marked on AO4: analyse and evaluate the work of others. The top level wants precise description of particular moments, analysis of how they created meaning, and a justified judgement of their effectiveness.",
            "Start by briefly explaining the moments you will discuss; then for each: what the performer did (voice, body, space), why, and how well it worked.",
            "Use subject terms accurately: pitch, pace, pause, inflection, accent; posture, gesture, gait, facial expression, proxemics, levels, eye contact."]),
        ("Planning", [
            "Prepare notes on three or four key moments with precise detail (a line, a pause, an exit) so you can adapt to any question.",
            "Include how the audience reacted – laughter, silence, tension – as evidence of effectiveness."])],
      [("Proxemics", "The use of space between performers to show relationships"), ("Multi-roling", "One performer playing several characters")],
      ["Retelling the plot of the production.", "Praise with no evidence (‘the acting was amazing’)."]),
    N("live-set", [
        ("Writing about set", [
            "Describe the set precisely: materials, colour, scale, levels, stage configuration, entrances and moving parts.",
            "Analyse how the set created location, period and mood, and how it helped the action at specific moments (scene changes, reveals).",
            "Evaluate: did it support the director’s concept? Was anything distracting or limiting?"]),
        ("Useful terms", [
            "Configurations: proscenium arch, thrust, traverse, in the round, end-on, promenade, site-specific.",
            "Set elements: flats, rostra, revolve, truck, trapdoor, fly system, cyclorama, projection."])],
      [("Revolve", "A rotating section of the stage floor"), ("Truck", "A platform on wheels for moving scenery")],
      ["Describing the set only as it looked at the start.", "Not linking design choices to their effect on the audience."]),
    N("live-lighting-sound", [
        ("Writing about lighting and sound", [
            "Name the lighting precisely: colour, intensity, angle, direction, focus, gobos, specials, follow spots, fades, snaps, blackouts.",
            "Name the sound precisely: live or recorded music, underscoring, effects, volume, direction, silence, amplification, motifs.",
            "Link each to a moment and an effect: ‘a slow fade to a single blue side light as she read the letter isolated her and made the moment feel cold’."]),
        ("Evaluating", [
            "Judge how far lighting and sound shaped atmosphere and focus, and how they worked with the acting and set.",
            "A balanced judgement can mention a moment that worked less well."])],
      [("Gobo", "A stencil in front of a light to project a pattern"), ("Underscoring", "Music played quietly under dialogue")],
      ["Writing ‘the lighting was dark to show it was sad’ – too vague.", "Discussing lighting and sound separately without considering their combined effect when asked."]),
    N("live-costume", [
        ("Writing about costume, make-up and masks", [
            "Describe fabric, colour, cut, fit, condition (new, worn, stained), accessories, hair and make-up.",
            "Analyse what costume told the audience about character, status, period and change across the play (costume changes, transformations).",
            "Evaluate how practical and effective it was for movement, lighting and the production’s style."]),
        ("Useful angles", [
            "Symbolism – a colour that links characters or marks a turning point.",
            "Masks and puppets – how performers handled them and the effect on the audience’s imagination."])],
      [("Silhouette", "The overall shape a costume gives the body"), ("Quick change", "A rapid costume change, often prepared in the wings")],
      ["Listing costumes without analysis.", "Ignoring how costume changed during the production."]),
    N("live-direction", [
        ("Writing about direction", [
            "Identify the director’s concept and interpretation, then show how staging, pace, actor–audience relationship and design elements carried it.",
            "Focus on a few moments in detail and explain how the elements combined.",
            "Evaluate the total dramatic effectiveness – how far the production achieved its aims for the audience."]),
        ("Useful terms", [
            "Blocking, stage pictures, tableau, pace and rhythm, transitions, ensemble, actor–audience relationship, style (naturalistic, physical, epic)."])],
      [("Concept", "The director’s overall idea for the production"), ("Tableau", "A frozen stage picture")],
      ["Talking about ‘the director’ without describing any staging.", "Evaluation that is only personal liking with no reasons."]),
    N("stagecraft", [
        ("Using terminology for marks", [
            "All three sections reward accurate subject terminology; use the precise term and then explain the effect.",
            "Practitioners: Stanislavski (naturalism, given circumstances, objectives), Brecht (epic theatre, alienation), Artaud (Theatre of Cruelty), "
            "Berkoff (total theatre), Complicité and Frantic Assembly (physical theatre and devising).",
            "Name the stage configuration and say how it shapes the actor–audience relationship."])],
      [("Given circumstances", "Stanislavski’s term for the facts of a character’s situation"), ("Theatre of Cruelty", "Artaud’s attack on the senses of the audience")],
      ["Using terms without explaining their effect.", "Confusing practitioners’ ideas (e.g. calling Stanislavski’s work ‘epic’)."]),
]

MCQS = [
    M("K-SC-X1", "stagecraft", "Which stage configuration has the audience on two opposite sides?", ["Traverse", "Thrust", "In the round", "Proscenium arch"], "A", 1,
      "In traverse staging the acting area runs between two facing audience banks."),
    M("K-SC-X2", "stagecraft", "Which practitioner is most associated with ‘given circumstances’ and character objectives?", ["Stanislavski", "Brecht", "Artaud", "Berkoff"], "A", 1,
      "Stanislavski’s system builds a truthful character from the facts of their situation."),
    M("K-SC-X3", "stagecraft", "A gobo is used to:", ["Project a pattern of light", "Amplify an actor’s voice", "Move scenery sideways", "Change the colour of a costume"], "A", 2,
      "A gobo is a cut-out stencil placed in a lantern."),
]
