"""AQA A-level Drama and Theatre (7262) topic tree, organised by set play, from the specification (version 1.9) and AQA's
set-play notes.

Component 1 Drama and theatre (7262/W): written exam, 3 hours, open book (clean copies of the set plays), 80 marks, 40%.
  Section A Drama through the ages: one essay (from a choice of two per play) on a List A play, 25 marks.
  Section B 20th and 21st century drama: one three-part question (3 x 10 marks) on an extract, printed in the Insert,
           from a List B play, 30 marks.
  Section C Live theatre production: one essay (from a choice of four) on a live production seen, 25 marks.
  Students must not answer on both Jerusalem and Brontë; Section C must be on a different play from Sections A and B.
Component 2 Creating original drama (practical, 30%): working notebook 40 + devised performance 20 = 60 marks.
Component 3 Making theatre (practical, 30%): Extract 3 performance 40 + reflective report 20 = 60 marks.

`kw` are (regex, weight) pairs used to sort the real AQA questions into topics (gen/pastidx.py).  Every Section A and B
question names its play, so play names carry a large weight; Section C questions are sorted by production element.
"""

SECTIONS = [
    {"n": 0, "name": "Section A · Drama through the ages (List A)", "short": "List A", "papers": (1,), "letter": "A", "group": "Section A"},
    {"n": 1, "name": "Section B · 20th and 21st century drama (List B)", "short": "List B", "papers": (1,), "letter": "B", "group": "Section B"},
    {"n": 2, "name": "Section C · Live theatre production", "short": "Live theatre", "papers": (1,), "letter": "C", "group": "Section C"},
    {"n": 3, "name": "Theatre-making knowledge for every section", "short": "Stagecraft", "papers": (1,), "letter": "All", "group": "Every section"},
]
MODULES = SECTIONS
OPTIONS, OPTION_NAME, OPTION_GROUP = {}, {}, {}
HEADING = {}

PAPERS = {
    1: {"code": "7262/W", "name": "Component 1", "long": "Drama and theatre (written exam)", "marks": 80, "time": "3 hours", "minutes": 180,
        "sections": (0, 1, 2, 3), "pct": 40,
        "layout": "Open book. Section A: one 25-mark essay on a List A play. Section B: three 10-mark parts on an extract from a List B play. "
                  "Section C: one 25-mark essay on a live production you have seen."},
}
REQUIRED_PRACTICALS = []

# (code, slug, name, section, summary, keywords)
_T = [
    # ---------------------------------------------------------------- List A
    ("A1", "antigone", "Sophocles: Antigone", 0,
     "Greek tragedy (c. 441 BC, Fagles translation): Antigone buries her brother Polynices against Creon's edict. Chorus of Theban elders, "
     "Tiresias, Haemon, Ismene, Eurydice, the Sentry and Messenger. Context: the City Dionysia, the amphitheatre, masks, three actors, divine and "
     "human law, the polis, the role of women, catharsis.",
     [(r"antigone", 20), (r"creon|tiresias|haemon|ismene|polynices|eurydice|sophocles", 12)]),
    ("A2", "much-ado", "Shakespeare: Much Ado About Nothing", 0,
     "Comedy (c. 1598): the 'merry war' of Beatrice and Benedick, the deception of Claudio and the shaming of Hero, Don John's plot, Dogberry and "
     "the Watch. Context: Elizabethan playhouses, honour and female chastity, social rank, Messina, soldiers returning from war, masques.",
     [(r"much ado", 20), (r"beatrice|benedick|claudio|\bhero\b|dogberry|don john|don pedro|leonato|borachio|verges", 12)]),
    ("A3", "servant", "Goldoni: A Servant to Two Masters", 0,
     "Commedia-based comedy (1746, Lee Hall's version): Truffaldino serves two masters, Florindo and Beatrice (disguised as her dead brother). "
     "Pantaloon, Clarice, Silvio, the Doctor, Smeraldina, Brighella. Context: commedia dell'arte stock types, lazzi, masks, 18th-century Venice, "
     "Goldoni's reform towards written comedy.",
     [(r"servant (to|of) two masters|goldoni", 20), (r"truffaldino|pantalo|clarice|silvio|smeraldina|florindo|brighella|lombardi", 12), (r"florindo|federigo|rasponi", 14)]),
    ("A4", "hedda", "Ibsen: Hedda Gabler", 0,
     "Naturalist drama (1890): Hedda, newly married to Tesman, burns Løvborg's manuscript and shoots herself. Judge Brack, Thea Elvsted, Aunt Juju, "
     "Berte. Context: Norwegian bourgeois society, the 'well-made play', women's freedom, the General's pistols, naturalism and the box set.",
     [(r"hedda", 20), (r"tesman|l(ø|o)vborg|lovborg|\bbrack\b|elvsted|thea\b|aunt juju|ibsen", 12)]),
    ("A5", "chalk-circle", "Brecht: The Caucasian Chalk Circle", 0,
     "Epic theatre (1944): the prologue's valley dispute; Grusha saves the Governor's child Michael during a revolution; Azdak becomes judge and "
     "sets the chalk-circle test. The Singer, Simon, the Ironshirts. Context: Brecht's epic theatre (Verfremdung, gestus, songs, placards, "
     "multi-roling), Marxism, the Second World War, Soviet Georgia.",
     [(r"caucasian chalk circle|chalk circle", 20), (r"grusha|azdak|natella|abashwili|simon|singer|ironshirt|brecht|yussup|michael", 10)]),
    ("A6", "anarchist", "Fo: Accidental Death of an Anarchist", 0,
     "Political farce (1970): the Maniac impersonates a judge to expose a police cover-up of an anarchist's 'fall' from a fourth-floor window. "
     "Bertozzo, Pissani, the Superintendent, Feletti the journalist. Context: the 1969 Piazza Fontana bombing and the death of Giuseppe Pinelli, "
     "Italian politics, commedia and giullare traditions, improvisation and topical updating.",
     [(r"accidental death|anarchist|\bfo\b:", 20), (r"maniac|bertozzo|pissani|superintendent|feletti", 12)]),
    ("A7", "jerusalem", "Butterworth: Jerusalem", 0,
     "Contemporary state-of-the-nation play (2009): Johnny 'Rooster' Byron's last day in his caravan in a Wiltshire wood on St George's Day, facing "
     "eviction. Ginger, Lee, Davey, Phaedra, Dawn, Troy Whitworth, the Professor, Wesley. Context: English folk myth, rural Englishness, "
     "council power and the 'New Estate', the Flintock Fair.",
     [(r"jerusalem|butterworth", 20), (r"rooster|johnny|byron|ginger|phaedra|wesley|troy whitworth|\bdavey\b", 12)]),
    # ---------------------------------------------------------------- List B
    ("B1", "yerma", "Lorca: Yerma", 1,
     "Rural tragedy (1934): Yerma longs for a child in a loveless marriage to Juan and finally strangles him. Victor, Maria, the Old Pagan Woman, "
     "the Washerwomen, Dolores, the pilgrimage. Context: 1930s Andalusia, honour and Catholicism, women's roles, Lorca's poetic and symbolic theatre.",
     [(r"yerma|lorca", 20), (r"pagan woman|washerwom|dolores|victor\b|juan\b", 10)]),
    ("B2", "glass-menagerie", "Williams: The Glass Menagerie", 1,
     "Memory play (1944): Tom narrates his past with his mother Amanda and his fragile sister Laura; the Gentleman Caller, Jim O'Connor. Context: "
     "1930s St Louis and the Depression, the Southern belle, screen legends and music, plastic theatre, the fire escape.",
     [(r"glass menagerie|tennessee williams|williams:", 20), (r"amanda|laura|gentleman caller|jim o.connor|\btom\b", 10)]),
    ("B3", "metamorphosis", "Berkoff: Metamorphosis", 1,
     "Total theatre adaptation of Kafka (1969): Gregor Samsa wakes as an insect; Mr and Mrs Samsa, Greta, the Chief Clerk, the Lodger. Context: "
     "Berkoff's physical theatre, mime, ensemble, the scaffold-cage set, Kafka's Prague, work and the family.",
     [(r"metamorphosis|berkoff", 20), (r"gregor|samsa|greta|chief clerk|lodger", 12)]),
    ("B4", "our-countrys-good", "Wertenbaker: Our Country's Good", 1,
     "Play (1988) after Keneally's novel: convicts in the first fleet to Botany Bay (1789) rehearse The Recruiting Officer under Ralph Clark. "
     "Liz Morden, Mary Brenham, Wisehammer, Sideway, Dabby Bryant, Harry Brewer, Governor Phillip, Major Ross. Context: transportation, punishment "
     "and redemption, the theatre's power, multi-roling, 1980s Thatcherite prisons debate.",
     [(r"our country.s good|wertenbaker", 20), (r"ralph|liz morden|mary brenham|wisehammer|sideway|dabby|harry brewer|major ross|governor phillip|arscott|ketch", 10)]),
    ("B5", "cloud-nine", "Churchill: Cloud Nine", 1,
     "Play (1979): Act One in colonial Africa in 1880, Act Two in London in 1979 (but only 25 years later for the characters). Clive, Betty (played "
     "by a man), Edward (played by a woman), Joshua, Harry Bagley, Ellen, Mrs Saunders, Victoria, Lin, Gerry. Context: empire, gender and "
     "sexuality, cross-casting and doubling, Joint Stock workshops.",
     [(r"cloud nine|churchill", 20), (r"clive|betty|edward|joshua|harry bagley|mrs saunders|victoria|\blin\b|gerry|ellen", 10)]),
    ("B6", "bronte", "Teale: Brontë", 1,
     "Play (2005, Shared Experience): Charlotte, Emily and Anne at Haworth with their father Patrick and brother Branwell; their fictional "
     "characters (Cathy, Heathcliff, Rochester, Bertha) appear on stage. Context: Victorian women writers and pseudonyms, the moors, physical "
     "theatre and the externalising of the inner life.",
     [(r"bront(ë|e)|teale", 20), (r"charlotte|emily|anne\b|branwell|heathcliff|rochester|bertha|haworth|arthur", 10)]),
    ("B7", "three-sisters", "Ellams: Three Sisters", 1,
     "Ellams's version of Chekhov (2019): Lolo, Nne Chukwu and Udo, three Igbo sisters in Owerri during the Nigerian Civil War (1967–70), longing to "
     "return to Lagos. Context: Biafra, colonial legacy, language and music, the National Theatre production.",
     [(r"three sisters|ellams", 20), (r"lolo|nne chukwu|udo\b|biafra|dimgba|abosi|igwe", 10)]),
    ("B8", "the-convert", "Gurira: The Convert", 1,
     "Play (2012): in 1895–97 Rhodesia, Jekesai becomes Ester, servant to the Catholic convert Chilford; Mai Tamba, Tamba, Chancellor, Prudence, "
     "Uncle. Context: colonialism and Christianity, the First Chimurenga, language and identity.",
     [(r"the convert|gurira", 20), (r"jekesai|ester\b|chilford|mai tamba|prudence|chancellor|tamba", 10)]),
    # ---------------------------------------------------------------- Section C
    ("C1", "live-performance", "Live theatre: performers and performance skills", 2,
     "How performers used voice, physicality, movement, characterisation, multi-roling, ensemble and actor–audience relationship at particular "
     "moments, and their contribution to the production's total dramatic effectiveness.",
     [(r"performer|performance skills|vocal|physical skills|movement|multi-rol|ensemble|actor|characteris", 6)]),
    ("C2", "live-set", "Live theatre: set, staging and space", 2,
     "Set design, staging configuration, scale, levels, entrances, scene changes, props and the use of space; how the set supported the action and "
     "created location, period and atmosphere.",
     [(r"\bset\b|set design|staging|stage space|scenery|props|revolve|projection|multimedia", 7)]),
    ("C3", "live-lighting-sound", "Live theatre: lighting and sound", 2,
     "Lighting (colour, intensity, angle, gobos, specials, transitions) and sound (live and recorded music, effects, amplification, underscoring); "
     "how they created mood, focus, time and place.",
     [(r"lighting|light\b|sound|music|soundscape", 7)]),
    ("C4", "live-costume", "Live theatre: costume, make-up, masks and puppets", 2,
     "Costume, hair, make-up, masks and puppetry: period, character, status, colour and fabric, transformation and symbolism.",
     [(r"costume|make-up|mask|puppet|hair", 8)]),
    ("C5", "live-direction", "Live theatre: direction and the production as a whole", 2,
     "Directorial concept, interpretation, style and genre, pace and rhythm, actor–audience relationship, the impact of combined elements on the "
     "audience and the total dramatic effectiveness of the production.",
     [(r"director|directorial|direction|interpretation|style|genre|actor.audience|tension|atmosphere|dramatic effectiveness", 3)]),
    # ---------------------------------------------------------------- all sections
    ("S", "stagecraft", "Stagecraft, theatre practitioners and terminology", 3,
     "Stage configurations, design vocabulary, performance vocabulary, theatre practitioners (Stanislavski, Brecht, Artaud, Berkoff, Complicite, "
     "Frantic Assembly, Kneehigh, Punchdrunk, Splendid), context and how meaning is communicated to an audience.",
     [(r"stanislavski|artaud|complicite|frantic|kneehigh|punchdrunk|practitioner", 8), (r"proscenium|thrust|traverse|in the round|promenade", 6)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": s["papers"],
                   "order": i, "option": None, "group": s["group"], "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
LIST_A = [t["slug"] for t in TOPICS if t["module"] == 0]
LIST_B = [t["slug"] for t in TOPICS if t["module"] == 1]
LIVE = [t["slug"] for t in TOPICS if t["module"] == 2]
