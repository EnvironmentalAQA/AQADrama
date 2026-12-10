"""Revision notes and quick checks for every 7262 topic.  Notes summarise plays and contexts in our own words – no play text
is reproduced.  Quick checks are written with the right answer first; build.py spreads the answer letters evenly."""
from gen.model import Note, M


def N(topic, sections, keys=(), mistakes=()):
    return Note(topic, sections, keys=list(keys), mistakes=list(mistakes))


SECA = ["Section A gives two questions per play: answer one. You write as a director, performer or designer about two (sometimes two or three) "
        "separate sections, and every answer must use the play's social, cultural and/or historical context.",
        "A 'section' is a continuous unit of action, interaction, monologue or dialogue longer than a single page."]
SECB = ["Section B prints an extract in the Insert and asks three 10-mark questions: one as a director, one as a performer, one as a designer. "
        "Refer to precise lines (by line number) and keep every idea consistent with the play as a whole and its context."]

NOTES = [
    N("antigone", [("The play", ["Greek tragedy by Sophocles (c. 441 BC); Robert Fagles's translation is the edition AQA sets questions from.",
                                  "After a civil war in which the brothers Eteocles and Polynices kill each other, King Creon forbids burial of Polynices. Antigone buries him, is "
                                  "caught by the Sentry and sentenced to be walled up alive. Haemon (her betrothed, Creon's son) pleads for her; Tiresias warns Creon; Creon "
                                  "relents too late – Antigone has hanged herself, Haemon kills himself, and Queen Eurydice follows."]),
                   ("Context and staging", ["Performed at the City Dionysia in a vast open-air theatre; three masked male actors and a Chorus that sang and danced.",
                                            "Conflicts: divine law versus state law, family versus city, male authority versus a defiant woman; catharsis (pity and fear).",
                                            "Productions range from classical (masks, stone, choral movement) to modern dictatorships (uniforms, surveillance)."]),
                   ("Section A", SECA)],
      [("Hubris", "Excessive pride that leads to a fall"), ("Anagnorisis", "The tragic hero's moment of recognition"), ("Catharsis", "Release of pity and fear")],
      ["Retelling the plot instead of giving practical ideas.", "Bolting on context instead of using it to shape the staging."]),
    N("much-ado", [("The play", ["Shakespeare's comedy (c. 1598), set in Messina. Don Pedro's soldiers return from war; Claudio falls for Hero; Benedick and Beatrice trade insults "
                                  "until friends trick each into believing the other is in love. Don John fakes Hero's infidelity; Claudio shames her at the altar; the Friar "
                                  "fakes her death; Dogberry's Watch uncovers the plot; Claudio marries the 'cousin' who is Hero, and Beatrice and Benedick admit their love."]),
                   ("Context and staging", ["Honour and female chastity, rank, masks and courtship, soldiers' camaraderie; comedy that nearly becomes tragedy.",
                                            "Popular settings: Elizabethan, Regency, post-1945 (soldiers home from war), modern."]),
                   ("Section A", SECA)],
      [("Gulling", "Tricking a character, as in the orchard scenes"), ("Malapropism", "Using the wrong word that sounds similar – Dogberry's speciality")]),
    N("servant", [("The play", ["Goldoni (1746), set by AQA in Lee Hall's version. Truffaldino, always hungry, secretly serves two masters: Beatrice (disguised as her dead brother "
                                 "Federigo) and her lover Florindo, who killed Federigo. Pantaloon's daughter Clarice was promised to 'Federigo' but loves Silvio, son of "
                                 "Dr Lombardi. Mix-ups (letters, trunks, two dinners) end with every couple united, including Truffaldino and Smeraldina."]),
                  ("Context and staging", ["Commedia dell'arte: stock characters, masks, lazzi (comic routines), direct address and improvisation; Goldoni's move to written comedy.",
                                           "Fast pace, many entrances and exits, slapstick, music; One Man, Two Guvnors is a modern adaptation."]),
                  ("Section A", SECA)],
      [("Lazzi", "Rehearsed comic routines of commedia"), ("Innamorati", "The young lovers of commedia")]),
    N("hedda", [("The play", ["Ibsen (1890). Hedda, daughter of General Gabler, returns from a long honeymoon with the dull academic Tesman. Her old admirer Løvborg, reformed by "
                               "Thea Elvsted, has written a brilliant book. Hedda burns his only manuscript, gives him one of her father's pistols and urges him to die "
                               "'beautifully'. He dies sordidly; Judge Brack recognises the pistol and gains power over her; she shoots herself."]),
                ("Context and staging", ["Naturalism, the box set, the 'well-made play'; bourgeois respectability and the trapped position of women.",
                                         "Symbols: the pistols, the manuscript, the General's portrait, the piano, Thea's hair, Aunt Juliana's hat."]),
                ("Section A", SECA)],
      [("Naturalism", "Theatre that aims at the detailed illusion of real life"), ("Box set", "A three-walled room set behind the fourth wall")]),
    N("chalk-circle", [("The play", ["Brecht (1944). A Prologue in Soviet Georgia sets up a dispute over a valley. The Singer then tells how, during a coup, the Governor's wife "
                                      "abandons her baby Michael; the kitchen maid Grusha rescues him, flees to the mountains and makes great sacrifices. The rogue Azdak "
                                      "becomes judge and, in the chalk-circle test, gives the child to Grusha, who will not pull him."]),
                       ("Context and staging", ["Epic theatre: Verfremdungseffekt (making strange), gestus, narration, songs, placards, half-masks for the rulers, "
                                                "multi-roling, minimal sets, bright light; the audience is meant to judge, not just feel.",
                                                "Marxist ideas: things belong to those who are good for them."]),
                       ("Section A", SECA)],
      [("Verfremdungseffekt", "Distancing that makes the familiar strange so the audience thinks critically"), ("Gestus", "A gesture or attitude that shows a social relationship")]),
    N("anarchist", [("The play", ["Dario Fo (1970). A Maniac with a gift for impersonation, arrested in a Milan police station, takes on disguises (a judge, a forensic expert, a "
                                   "bishop) to expose the police's contradictory accounts of an anarchist who 'fell' from a fourth-floor window. A journalist, Feletti, "
                                   "arrives; the ending can be played several ways."]),
                    ("Context and staging", ["Based on the death of Giuseppe Pinelli after the 1969 Piazza Fontana bombing; political satire on state violence.",
                                             "Farce, slapstick, direct address and topical updating; Fo's giullare and commedia roots."]),
                    ("Section A", SECA)]),
    N("jerusalem", [("The play", ["Jez Butterworth (2009). On St George's Day, Johnny 'Rooster' Byron – storyteller, dealer, outlaw – faces eviction from his caravan in a Wiltshire "
                                   "wood. Young people (Ginger, Lee, Davey, Pea, Tanya) hang around; his ex Dawn brings their son Marky; Troy Whitworth beats him over his "
                                   "missing stepdaughter Phaedra. Alone, Rooster beats a drum and calls on the giants."]),
                    ("Context and staging", ["Englishness, myth and the countryside, class and authority, the 'New Estate'; naturalistic woodland set.",
                                             "You must not answer on both Jerusalem (Section A) and Brontë (Section B)."]),
                    ("Section A", SECA)]),
    N("yerma", [("The play", ["Lorca (1934), a 'tragic poem' in three acts. Yerma longs for a child in her marriage to Juan, who cares more for his land and honour. She is "
                               "drawn to the shepherd Victor, consults the Old Pagan Woman and the sorceress Dolores, and at the pilgrimage, when she learns Juan never "
                               "wanted children, she strangles him."]),
                ("Context and staging", ["Rural Andalusia, Catholic honour codes, women's confinement; Lorca's poetry, song and symbolism (water, earth, dryness).",
                                         "Scenes: the home (Act 1 Sc 1), the fields (1.2), the stream (2.1), the house watched by Juan's sisters (2.2), Dolores's house (3.1), the pilgrimage (3.2)."]),
                ("Section B", SECB)]),
    N("glass-menagerie", [("The play", ["Tennessee Williams (1944), a 'memory play' in seven scenes narrated by Tom. In a St Louis apartment, Amanda clings to her Southern past "
                                         "and worries about her shy daughter Laura. Tom, trapped in a warehouse job, brings home a gentleman caller, Jim, who is already "
                                         "engaged. Tom leaves but cannot forget Laura."]),
                          ("Context and staging", ["The Depression, the Southern belle, plastic theatre (screen legends, music, dim lighting), the fire escape, the "
                                                   "glass unicorn."]),
                          ("Section B", SECB)]),
    N("metamorphosis", [("The play", ["Steven Berkoff's adaptation (1969) of Kafka. Gregor Samsa, a travelling salesman who supports his family, wakes as an insect. The Chief "
                                       "Clerk is horrified; his sister Greta feeds him; his father attacks him with an apple; lodgers are taken in; Gregor dies and the family "
                                       "feel freed."]),
                        ("Context and staging", ["Total theatre: mime, stylised ensemble movement, the scaffold/cage set, percussion and vocal sound, white-faced make-up.",
                                                 "Themes: alienation, work and the family's dependence on Gregor."]),
                        ("Section B", SECB)]),
    N("our-countrys-good", [("The play", ["Timberlake Wertenbaker (1988), from Thomas Keneally's novel. In the penal colony at Sydney Cove, Lieutenant Ralph Clark stages "
                                           "Farquhar's The Recruiting Officer with convicts. Officers argue about whether theatre can reform; Liz Morden, condemned to hang, "
                                           "is saved and performs."]),
                            ("Context and staging", ["Transportation, flogging and hanging, class; Wertenbaker's 1980s context of prison and education debates; "
                                                     "doubling of officers and convicts; short titled scenes."]),
                            ("Section B", SECB)]),
    N("cloud-nine", [("The play", ["Caryl Churchill (1979). Act One: a Victorian family in colonial Africa (Clive, Betty played by a man, Edward played by a woman, Joshua "
                                    "played by a white actor). Act Two: London 1979, but only 25 years later for the characters, as they explore new freedoms."]),
                     ("Context and staging", ["Empire, gender and sexuality; cross-casting and doubling make the audience see roles as constructed.",
                                              "Created through Joint Stock workshops."]),
                     ("Section B", SECB)]),
    N("bronte", [("The play", ["Polly Teale (2005, Shared Experience). The Brontë sisters at Haworth with their father Patrick and brother Branwell write novels under male "
                                "names. Their fictional characters – Cathy and Heathcliff, Bertha and Rochester – appear on stage beside them."]),
                 ("Context and staging", ["Victorian expectations of women, isolation, illness and death; physical theatre externalising inner life.",
                                          "You must not answer on both Jerusalem and Brontë."]),
                 ("Section B", SECB)]),
    N("three-sisters", [("The play", ["Inua Ellams's version of Chekhov (2019, National Theatre), set in Owerri during the Nigerian Civil War (1967–70). Three Igbo sisters, "
                                       "Lolo, Nne Chukwu and Udo, long to return to Lagos as war closes in."]),
                        ("Context and staging", ["Biafra, colonialism, family and community; music and language; Chekhov's mood of longing relocated."]),
                        ("Section B", SECB)]),
    N("the-convert", [("The play", ["Danai Gurira (2012), set in colonial Rhodesia, 1895–97. Jekesai flees a forced marriage and becomes Ester, servant to Chilford, a Shona "
                                     "Catholic convert. The First Chimurenga uprising tests every character's loyalties."]),
                      ("Context and staging", ["Colonialism and Christianity, language and names, identity; Mai Tamba's mixture of faiths."]),
                      ("Section B", SECB)]),
    N("live-performance", [("Writing about performers", ["Name the performer if you can; describe exact moments: voice (pitch, pace, pause, tone), body (posture, gait, gesture, "
                                                         "facial expression), space and interaction.",
                                                         "Analyse why it worked and evaluate its contribution to the whole production."])]),
    N("live-set", [("Writing about set and staging", ["Configuration, scale, materials, colour, levels, entrances, scene changes, props, multimedia; link to themes and style."])]),
    N("live-lighting-sound", [("Writing about lighting and sound", ["Lighting: colour, intensity, angle, gobos, specials, timing. Sound: music, effects, live and recorded, "
                                                                    "volume, silence. Explain effects at precise moments."])]),
    N("live-costume", [("Writing about costume", ["Colour, fabric, cut, silhouette, condition, accessories, hair and make-up, masks and puppets; status and period."])]),
    N("live-direction", [("Writing about direction", ["Concept, style, pace, blocking, actor–audience relationship, combined elements, the total dramatic effectiveness."])],
      mistakes=["Narrating the plot.", "Generalising instead of describing particular moments.", "Forgetting to evaluate."]),
    N("stagecraft", [("Stage configurations", ["Proscenium arch, thrust, traverse, in the round, end-on, promenade, site-specific, immersive."]),
                     ("Practitioners (Components 2 and 3)", ["Stanislavski (naturalism, given circumstances, objectives), Brecht (epic), Artaud (Theatre of Cruelty), "
                                                             "Berkoff (total theatre), Complicite, Frantic Assembly, Kneehigh, Punchdrunk, Splendid."])]),
]

MCQS = [
    M("K-AN-1", "antigone", "Why does Creon forbid the burial of Polynices?", ["Polynices attacked Thebes", "Polynices insulted the gods", "Polynices married Antigone", "Polynices killed Haemon"], "A", 1, "He led an army against the city."),
    M("K-AN-2", "antigone", "Who warns Creon that the gods are angry?", ["Tiresias", "The Sentry", "Ismene", "Eurydice"], "A", 1, "The blind prophet."),
    M("K-AN-3", "antigone", "Antigone was first performed at:", ["The City Dionysia in Athens", "The Globe Theatre", "The Roman Colosseum", "A medieval church"], "A", 1, "A religious festival of drama."),
    M("K-MA-1", "much-ado", "Who tricks Claudio into thinking Hero is unfaithful?", ["Don John", "Don Pedro", "Benedick", "Leonato"], "A", 1, "With Borachio's help."),
    M("K-MA-2", "much-ado", "Who uncovers the plot against Hero?", ["Dogberry and the Watch", "Beatrice", "The Friar", "Antonio"], "A", 1, "Despite their incompetence."),
    M("K-SE-1", "servant", "Beatrice disguises herself as:", ["Her dead brother Federigo", "A servant", "A doctor", "Florindo"], "A", 1, "To find Florindo."),
    M("K-SE-2", "servant", "Commedia's rehearsed comic routines are called:", ["Lazzi", "Gestus", "Asides", "Tableaux"], "A", 1, "Singular lazzo."),
    M("K-HG-1", "hedda", "What does Hedda burn?", ["Løvborg's manuscript", "Tesman's letters", "The General's portrait", "Thea's diary"], "A", 1, "His only copy."),
    M("K-HG-2", "hedda", "Who has power over Hedda at the end?", ["Judge Brack", "Tesman", "Aunt Juliana", "Berte"], "A", 1, "He recognises the pistol."),
    M("K-CC-1", "chalk-circle", "Who rescues the Governor's baby?", ["Grusha", "Natella", "Azdak", "Aniko"], "A", 1, "A kitchen maid."),
    M("K-CC-2", "chalk-circle", "Making the familiar strange so the audience thinks critically is:", ["Verfremdungseffekt", "Catharsis", "Naturalism", "Lazzi"], "A", 1, "Brecht's distancing effect."),
    M("K-AD-1", "anarchist", "The play was inspired by the death of:", ["Giuseppe Pinelli", "Aldo Moro", "Benito Mussolini", "Pier Paolo Pasolini"], "A", 2, "After the Piazza Fontana bombing, 1969."),
    M("K-AD-2", "anarchist", "The Maniac's skill is:", ["Impersonation", "Juggling", "Singing", "Magic"], "A", 1, "He takes on disguises."),
    M("K-JE-1", "jerusalem", "Jerusalem takes place on:", ["St George's Day", "Christmas Day", "Midsummer's Eve", "New Year's Day"], "A", 1, "The day of the Flintock Fair."),
    M("K-JE-2", "jerusalem", "Which pair can't both be answered on in the exam?", ["Jerusalem and Brontë", "Antigone and Yerma", "Hedda Gabler and Cloud Nine", "Much Ado and Metamorphosis"], "A", 1, "AQA's rule."),
    M("K-YE-1", "yerma", "Yerma's husband is:", ["Juan", "Victor", "Miguel", "Pedro"], "A", 1, "Victor is the shepherd she is drawn to."),
    M("K-YE-2", "yerma", "Yerma is set in:", ["Rural Andalusia", "Madrid", "Barcelona", "Mexico"], "A", 1, "Southern Spain."),
    M("K-GM-1", "glass-menagerie", "Who narrates The Glass Menagerie?", ["Tom", "Amanda", "Laura", "Jim"], "A", 1, "A memory play."),
    M("K-GM-2", "glass-menagerie", "Which glass animal breaks?", ["The unicorn", "The horse", "The swan", "The deer"], "A", 1, "Losing its horn."),
    M("K-ME-1", "metamorphosis", "Gregor's sister is:", ["Greta", "Anna", "Clara", "Elsa"], "A", 1, "She feeds him."),
    M("K-ME-2", "metamorphosis", "Berkoff's style is often called:", ["Total theatre", "Naturalism", "Kitchen-sink drama", "Melodrama"], "A", 1, "Physical, stylised."),
    M("K-OC-1", "our-countrys-good", "The convicts rehearse:", ["The Recruiting Officer", "Hamlet", "The Beggar's Opera", "She Stoops to Conquer"], "A", 1, "By Farquhar."),
    M("K-OC-2", "our-countrys-good", "Who directs the convicts' play?", ["Ralph Clark", "Major Ross", "Harry Brewer", "Governor Phillip"], "A", 1, "A lieutenant."),
    M("K-CN-1", "cloud-nine", "In Act One, Betty is played by:", ["A man", "A child", "A puppet", "The same actor as Clive"], "A", 1, "Cross-casting."),
    M("K-CN-2", "cloud-nine", "How much time passes for the characters between Acts One and Two?", ["25 years", "100 years", "5 years", "50 years"], "A", 2, "Though historically about a century."),
    M("K-BR-1", "bronte", "Brontë was created by:", ["Shared Experience", "Kneehigh", "Complicite", "Frantic Assembly"], "A", 2, "Polly Teale's company."),
    M("K-BR-2", "bronte", "The sisters' brother is:", ["Branwell", "Arthur", "Patrick", "Heathcliff"], "A", 1, "His decline is part of the play."),
    M("K-TS-1", "three-sisters", "Ellams's Three Sisters is set during:", ["The Nigerian Civil War", "The Russian Revolution", "The First World War", "The Boer War"], "A", 1, "1967–70."),
    M("K-CV-1", "the-convert", "Jekesai is renamed:", ["Ester", "Prudence", "Mary", "Grace"], "A", 1, "By Chilford."),
    M("K-CV-2", "the-convert", "The Convert is set in:", ["Colonial Rhodesia", "Nigeria", "South Africa", "Kenya"], "A", 1, "1895–97."),
    M("K-LP-1", "live-performance", "Section C answers must:", ["Be about a different play from Sections A and B", "Be about a set play", "Be about a film", "Be about your own devised piece"], "A", 1, "AQA's rule."),
    M("K-LS-1", "live-set", "A stage with the audience on two facing sides is:", ["Traverse", "Thrust", "In the round", "Proscenium"], "A", 1, "Like a catwalk."),
    M("K-LL-1", "live-lighting-sound", "A metal stencil that projects a pattern of light is a:", ["Gobo", "Gel", "Flat", "Cyclorama"], "A", 1, "Placed in a profile spot."),
    M("K-LC-1", "live-costume", "A puppet operated by visible puppeteers in black is typical of:", ["Bunraku", "Shadow puppetry", "Glove puppetry", "Marionettes"], "A", 2, "Japanese tradition."),
    M("K-LD-1", "live-direction", "In Section C you must state:", ["The piece, company/director, date, venue and medium", "Only the title", "Your ticket price", "Your seat number"], "A", 1, "At the start of the answer."),
    M("K-SC-1", "stagecraft", "Theatre of Cruelty is associated with:", ["Artaud", "Stanislavski", "Brecht", "Berkoff"], "A", 1, "Assault on the senses."),
    M("K-SC-2", "stagecraft", "A stage with the audience on three sides is:", ["Thrust", "Traverse", "Proscenium", "End-on"], "A", 1, "Like the Globe."),
]
