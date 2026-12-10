"""Section C practice questions: one 25-mark essay on a live theatre production the student has seen, marked on AQA's
five-level grid (AO4: analyse and evaluate the work of others).  Each starts with a 'briefly explain' task and ends by
evaluating the contribution to the production's total dramatic effectiveness, as AQA's questions do."""
from gen.model import Q, P, lv

RUBRIC = ("At the beginning of your answer state the name of the piece, the company and/or director, the date you saw it, the venue, and "
          "whether it was live theatre, live theatre streamed or digital theatre. The production must be different from the plays you write about "
          "in Sections A and B.<br><br>")

COMMON = ["AO4: precise, vivid description of particular moments (not the whole plot), using accurate subject terminology",
          "AO4: analysis of how and why the element created meaning or effect for the audience at those moments",
          "AO4: evaluation of the contribution to the total dramatic effectiveness of the production, linked to its intentions, style and context",
          "AO4: a personal, justified judgement of success, supported by evidence from the production"]


def C(qid, topic, text, content, d=3, title=""):
    return Q(qid, topic, title=title, kind="c", parts=[P(RUBRIC + text, 25, lv(25, "c") + content + COMMON, d=d, lines=0)])


QUESTIONS = [
    C("C-01", "live-lighting-sound", "Briefly explain how lighting was used at particular moments to create mood and atmosphere. Analyse and evaluate the "
      "contribution of the lighting design to the total dramatic effectiveness of the production.",
      ["AO4: lighting terms: colour (gels, LED), intensity, angle (side, back, top), focus, gobos, specials, follow spots, fades, snaps, blackouts"], title="Lighting and mood"),
    C("C-02", "live-lighting-sound", "Briefly explain how sound and music were used at particular moments to support the action. Analyse and evaluate "
      "the contribution of sound to the total dramatic effectiveness of the production.",
      ["AO4: live and recorded sound, underscoring, sound effects, volume, direction (surround), silence, amplification, motifs"], title="Sound and music"),
    C("C-03", "live-lighting-sound", "Briefly explain how lighting and sound were used in combination at particular moments to create dramatic impact. "
      "Analyse and evaluate the contribution of these combined elements to the total dramatic effectiveness of the production.",
      ["AO4: timing of lighting and sound cues together; transitions; climaxes; contrasts of light/dark and sound/silence"], d=4, title="Lighting and sound combined"),
    C("C-04", "live-lighting-sound", "Briefly explain how lighting was used at particular moments to show changes of time or place. Analyse and evaluate "
      "the contribution of lighting to the total dramatic effectiveness of the production.",
      ["AO4: colour temperature, cyclorama, gobo textures, cross-fades, area lighting defining locations"], title="Lighting time and place"),
    C("C-05", "live-lighting-sound", "Briefly explain how live music or song was used at particular moments. Analyse and evaluate its contribution to "
      "the total dramatic effectiveness of the production.",
      ["AO4: musicians on stage or hidden, actor-musicians, song as narrative or commentary, rhythm and pace"], title="Live music"),
    C("C-06", "live-lighting-sound", "Briefly explain how sound was used at particular moments to create tension. Analyse and evaluate the contribution "
      "of the sound design to the total dramatic effectiveness of the production.",
      ["AO4: rising drones, sudden effects, silence, heartbeat, volume building to climax"], title="Sound and tension"),
    C("C-07", "live-set", "Briefly explain how an interesting or imaginative set supported the action at particular moments. Analyse and evaluate the "
      "contribution of the set design to the total dramatic effectiveness of the production.",
      ["AO4: set terms: composite, permanent, naturalistic, abstract, levels, flats, trucks, revolves, flying, scale, materials, texture, colour"], title="Imaginative set"),
    C("C-08", "live-set", "Briefly explain how the staging configuration and use of the performance space affected the audience's experience at "
      "particular moments. Analyse and evaluate their contribution to the total dramatic effectiveness of the production.",
      ["AO4: proscenium, thrust, traverse, in the round, promenade, immersive; sight lines; actor–audience proximity"], title="Staging configuration"),
    C("C-09", "live-set", "Briefly explain how scene changes or transitions were handled at particular moments. Analyse and evaluate their contribution "
      "to the total dramatic effectiveness of the production.",
      ["AO4: choreographed transitions, revolves, flown pieces, blackouts versus visible changes, pace"], title="Transitions"),
    C("C-10", "live-set", "Briefly explain how projection or multimedia was used at particular moments. Analyse and evaluate its contribution to the "
      "total dramatic effectiveness of the production.",
      ["AO4: video projection, live camera, projection mapping, screens, scrims; integration with performers"], d=4, title="Multimedia"),
    C("C-11", "live-set", "Briefly explain how props or set pieces were used symbolically at particular moments. Analyse and evaluate their contribution "
      "to the total dramatic effectiveness of the production.",
      ["AO4: symbolic objects, transformation of props, multi-purpose set pieces"], title="Symbolic props"),
    C("C-12", "live-set", "Briefly explain how the set created a sense of period or location at particular moments. Analyse and evaluate the contribution "
      "of the set design to the total dramatic effectiveness of the production.",
      ["AO4: naturalistic detail or suggestion, materials, colours, research of period"], title="Period and location"),
    C("C-13", "live-costume", "Briefly explain how costume was used at particular moments to reveal character. Analyse and evaluate the contribution of "
      "the costume design to the total dramatic effectiveness of the production.",
      ["AO4: colour, fabric, cut, silhouette, condition, accessories, changes of costume"], title="Costume and character"),
    C("C-14", "live-costume", "Briefly explain how costume, hair and make-up were used to suggest period or status at particular moments. Analyse and "
      "evaluate their contribution to the total dramatic effectiveness of the production.",
      ["AO4: historical accuracy versus stylisation, status signals, wigs, make-up techniques"], title="Costume, hair and make-up"),
    C("C-15", "live-costume", "Briefly explain how masks or puppets were used at particular moments. Analyse and evaluate their contribution to the total "
      "dramatic effectiveness of the production.",
      ["AO4: types of mask or puppet (full, half, rod, bunraku, shadow), puppeteers' visibility, manipulation skills"], d=4, title="Masks and puppets"),
    C("C-16", "live-costume", "Briefly explain how a costume change or transformation was used at particular moments. Analyse and evaluate its "
      "contribution to the total dramatic effectiveness of the production.",
      ["AO4: quick changes, on-stage changes, symbolic transformation"], title="Costume transformation"),
    C("C-17", "live-performance", "Briefly explain how one performer used their vocal skills at particular moments to create character. Analyse and "
      "evaluate the contribution of this performer to the total dramatic effectiveness of the production.",
      ["AO4: pitch, pace, pause, tone, volume, accent, emphasis, inflection"], title="Vocal skills"),
    C("C-18", "live-performance", "Briefly explain how one performer used their physical skills at particular moments to create character. Analyse and "
      "evaluate the contribution of this performer to the total dramatic effectiveness of the production.",
      ["AO4: posture, gait, gesture, facial expression, stillness, use of space, energy"], title="Physical skills"),
    C("C-19", "live-performance", "Briefly explain how one performer used their performance skills at particular moments to portray more than one "
      "character. Analyse and evaluate the contribution of this multi-roling performer to the total dramatic effectiveness of the production.",
      ["AO4: differentiation of characters through voice, physicality, costume; speed of changes"], d=4, title="Multi-roling"),
    C("C-20", "live-performance", "Briefly explain how two or more performers used their movement and physical skills at particular moments to change "
      "the atmosphere on stage. Analyse and evaluate the contribution of these performers to the total dramatic effectiveness of the production.",
      ["AO4: ensemble movement, choreography, physical theatre, lifts, synchronised movement"], title="Ensemble movement"),
    C("C-21", "live-performance", "Briefly explain how two performers created a relationship between their characters at particular moments. Analyse "
      "and evaluate their contribution to the total dramatic effectiveness of the production.",
      ["AO4: proxemics, eye contact, physical contact, vocal interplay, status"], title="Relationship"),
    C("C-22", "live-performance", "Briefly explain how one performer created comedy at particular moments. Analyse and evaluate the contribution of "
      "this performer to the total dramatic effectiveness of the production.",
      ["AO4: comic timing, physical comedy, audience interaction, exaggeration"], title="Comedy"),
    C("C-23", "live-performance", "Briefly explain how one performer communicated a character's emotional journey at particular moments. Analyse and "
      "evaluate the contribution of this performer to the total dramatic effectiveness of the production.",
      ["AO4: development across the production, key turning points, subtlety and intensity"], d=4, title="Emotional journey"),
    C("C-24", "live-performance", "Briefly explain how a performer used direct address or interaction with the audience at particular moments. Analyse "
      "and evaluate the contribution of this to the total dramatic effectiveness of the production.",
      ["AO4: breaking the fourth wall, eye contact, asides, audience participation"], title="Direct address"),
    C("C-25", "live-performance", "Briefly explain how the chorus or ensemble was used at particular moments. Analyse and evaluate its contribution to "
      "the total dramatic effectiveness of the production.",
      ["AO4: choral speaking, movement, creating environments, commenting on action"], title="Chorus and ensemble"),
    C("C-26", "live-direction", "Briefly explain how the director created tension at particular moments. Analyse and evaluate the contribution of the "
      "direction to the total dramatic effectiveness of the production.",
      ["AO4: pace, pause, blocking, proxemics, use of design elements"], title="Directing tension"),
    C("C-27", "live-direction", "Briefly explain how the opening of the production engaged the audience. Analyse and evaluate the contribution of the "
      "opening to the total dramatic effectiveness of the production.",
      ["AO4: first image, establishing style, atmosphere, character introduction"], title="The opening"),
    C("C-28", "live-direction", "Briefly explain how the climax of the production was staged. Analyse and evaluate the contribution of the climax to the "
      "total dramatic effectiveness of the production.",
      ["AO4: build-up, combined elements, performers, audience response"], d=4, title="The climax"),
    C("C-29", "live-direction", "Briefly explain how the production's style or genre was communicated at particular moments. Analyse and evaluate the "
      "contribution of this to the total dramatic effectiveness of the production.",
      ["AO4: naturalism, physical theatre, epic, verbatim, immersive; conventions used"], title="Style and genre"),
    C("C-30", "live-direction", "Briefly explain how the production communicated its themes or message at particular moments. Analyse and evaluate the "
      "contribution of this to the total dramatic effectiveness of the production.",
      ["AO4: directorial concept, symbolism, combined elements"], title="Themes and message"),
    C("C-31", "live-direction", "Briefly explain how the ending of the production affected the audience. Analyse and evaluate the contribution of the "
      "ending to the total dramatic effectiveness of the production.",
      ["AO4: final image, resolution or ambiguity, lighting, sound, performers"], title="The ending"),
    C("C-32", "live-direction", "Briefly explain how the actor–audience relationship was established at particular moments. Analyse and evaluate its "
      "contribution to the total dramatic effectiveness of the production.",
      ["AO4: staging, direct address, immersion, proximity"], title="Actor–audience relationship"),
]
