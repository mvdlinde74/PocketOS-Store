# App journal format

A required part of every `raith-web-v1` app is `apps/<id>/JOURNAL.md`.
Write the chapter before app acceptance, then keep it with the submitted
revision. It is part of the app's public MIT-licensed contribution.

## Vincent's Spark — mandatory chapter masthead

At the very top of **every archival Markdown chapter**, put the original 58 × 58 ASCII
crown from [SPARK.txt](SPARK.txt) inside an unlabelled fenced code block.
Copy the rows exactly, including their leading spaces, using '#' for an
on-pixel and a space for an off-pixel (trailing off-pixels are implicit).
Do not rotate, crop, redesign, replace it with an emoji, or use an image, URL, HTML, external font or proprietary extension **in the archival source**. It is Vincent Teuben's
personal Spark, not a sprint award or a condition of the MIT license. Eline owns consistency; CP guards the
exact original; Senta reviews readability. Frank guards Vincent’s founder message.

Immediately below the crown, insert a blank line, a Markdown horizontal rule
(three hyphens), a blank line, the exact message in
[FOUNDER_MESSAGE.txt](FOUNDER_MESSAGE.txt), a blank line and another
horizontal rule followed by a blank line. Do not edit, translate, paraphrase,
omit or add to the signed message. It is Vincent’s personal thank-you to
the world, not a fictional character speaking or a license condition.

Follow the complete Spark header with a level-one chapter title. For the
first chapter immediately follow the title with the literal fiction
notice shown below (a blank line is allowed). Write at least one substantive
paragraph of original fiction. UTF-8, max 32 KiB. No URLs, images, raw HTML,
or links. Basic Markdown only: paragraphs, straight dialogue, occasional
**bold**, *italic* and a standalone horizontal rule for a scene change.
The crown is ordinary monospaced text, not an image dependency. A host may
still fail to open a valid file; never treat a saved-file receipt or link
alone as successful delivery. Always present the full story directly in the conversation immediately after build authorization, before lengthy tools/tests; put the readable title and prose first. Offer a standalone story-first HTML and plain-text reading edition, plus the archival Markdown/TXT. Do not force a reader through the large ASCII masthead or a broken viewer.
Markdown has no physical page boundaries; a page means a chapter, not a
screen or printer page. The offline Chronicles reader and standalone JOURNAL.html instead put title and prose first, then the pinned original PocketOS SVG crown and exact founder message at the end. The exact ASCII source is available in a collapsed section. STORY.txt is a plain story-first reading edition; JOURNAL.md and JOURNAL.txt remain byte-identical archival editions. The reader escapes contributed text and needs no JavaScript.

Example (the actual fenced crown must contain all 58 original rows):

```markdown
[exact fenced crown from SPARK.txt, no placeholder in actual journal]

---

Let’s create the future of personal computing together!

You just made PocketOS a little bit more personal!

Thank you so much!

Vincent Teuben.

---

# The title of the chapter

> Fictional office story — not a test or release report.

The office was quiet. Too quiet.
```

Append a new complete Spark header (crown and founder message) and separately titled chapter on updates; leave
all earlier bytes unchanged. The fiction notice stays with the first
chapter. Preserve accepted episodes exactly. Legacy title-only historical
and legacy crown-only chapters remain readable in the offline reader.

Do not declare imaginary tests PASS. Factual controls, runtime, review
and test results belong in the PR and preview status, not this story.

See [CREATE.md](CREATE.md) for tone, continuity, contributor review,
privacy and publication rules.

## The PocketOS Chronicles — editorial contract

**Come for the apps. Stay for the story.**

Vincent's intent is a continuing office comedy-drama that reads like a good
book or a favourite series, not a series of disconnected AI sprint reports.
Every authorized new app deserves an original episode, even when the app
is tiny. Make the story worth reading for someone who knows nothing about
the app or embedded software. An update can continue the serial as well.

### The world and its voices

- The established [team guide](https://github.com/vincentteuben/PocketOS/blob/main/doc/TEAM.md)
  is the character bible. Preserve personalities, relationships, the office
  setting, established quirks and consequences. Do not turn characters into
  interchangeable engineering job titles or caricatures.
- Keep dialogue idiomatic: CP, Bob and the fictional community manager Isis
  speak English; Lotti mixes Dutch and Jamaican-flavoured speech naturally;
  the other teammates normally speak Dutch; zZz uses very few words. Narration
  can follow the reader's preferred language. Respect established character
  voices rather than forcing every character to speak in every episode.
- Invite a small rotating cast. People have interests, rivalries, friendships
  and lives beyond the sprint. Give quiet characters room to surprise us.
  Vincent's founder role belongs to the fictional setting; any personal
  guest appearance or contributor-specific details require explicit consent.
- Keep PocketOS's distinctive irreverent, absurd, warm humour and reggae,
  hardstyle, hardware and office culture. Let jokes emerge from personalities
  and situations, not a quota of punchlines, stereotypes, emoji, or generic
  banter. Use running gags sparingly; let them evolve.

### Write scenes, not reports

- Senta's style rule: favour short, active sentences and short paragraphs
  (typically one to three sentences). Let action and natural dialogue set the
  pace; split long compound sentences, remove filler and avoid a wall of
  text. A memorable longer line is fine when it earns its place. Keep scene
  dividers and emphasis sparse; never use HTML, exotic Markdown or visuals
  that depend on the reader's renderer.
- Open on a concrete moment: something happening in the office, a strange
  object, a conversation interrupted, or the consequences of an earlier
  scene. Show the action through details, dialogue, timing and reactions.
- Give this episode a story of its own: a small desire, obstacle, reversal
  and payoff. The new app can inspire a situation or prop, but does not have
  to be the plot. A status meeting, per-person report, feature list or recap
  of today's commits is not a chapter.
- Aim for roughly 500–900 words of purposeful prose; vary length, pace,
  viewpoint and structure when the story calls for it. Never pad to hit a
  word count. Use a memorable chapter title rather than an app version.
- End on a satisfying beat, with room for an unresolved thread, a future
  encounter or occasionally a compelling cliffhanger. Not every chapter
  needs a twist or cliffhanger. Readers should want the next episode because
  they care about these characters, not because they are pressured to create
  apps, subscribe or spend LLM credits.
- At earned milestones Eline can invite a rotating teammate to co-design an
  original crown in the story, consistent with the team guide. Do not present
  fictional awards as a real image, an accepted milestone, or validation
  evidence. Actual crown artwork follows the separate maintainer ritual.

### Continuity across independent app contributions

1. Before drafting, read the team guide and up to three recent **accepted**
   episodes in official main's historical PR/commit merge order. Read the
   actual added chapter for each merge, including appended update chapters,
   rather than sorting application IDs or repeating an old chapter. Revisit
   an older chapter only when needed to resolve a callback.
2. Keep a working note in conversation of open plot threads, character
   developments, relationships and recurring props. Choose a real thread
   to develop or deliberately open a new one; do not dump the note into
   the final journal. If the accepted history is empty or unavailable,
   start a standalone episode and do not invent any predecessor as canon.
   Development examples are not accepted episodes.
3. Before submission, recheck official main for newly accepted chapters.
   Concurrent stories can be companion scenes or different perspectives
   from the same period. Do not contradict earlier accepted events, claim
   a false chronology or assign global chapter numbers in contributor
   branches. Resolve material continuity conflicts with the author.
4. Only the exact independently accepted and merged chapter becomes canon.
   Preserve accepted chapters verbatim; new episodes append on updates.
   The reading order across apps is the official acceptance history;
   the static reader (`tools/chronicles.py`) and generated `index.json` reconstruct
   it without a shared writable story counter. Prior accepted chapters cannot
   be rewritten; delisted apps are excluded from the reader. Same-commit
   chapters are tied, with app ID as the stable display order.
5. Present the complete chapter as prose first after build authorization, before lengthy work. Offer it again as standalone reading editions with the playable preview. Review the story alongside the app; the reader
   may request story revisions independently of app revisions.

### Editorial acceptance checklist

Before submission, check with the author and, independently, at maintainer
review:

- [ ] Every archival chapter begins with the exact Vincent Spark from SPARK.txt and
  the unmodified signed message from FOUNDER_MESSAGE.txt;
  no redraws, missing rows or reader-specific extensions.
- [ ] Sentences are short and clear, paragraphs breathe, and emphasis and
  scene breaks work in basic Markdown.
- [ ] The episode stands on its own and leaves a credible continuation.
- [ ] It follows the established voices, canon and privacy boundaries.
- [ ] It contains an actual scene, character interaction and a payoff,
  rather than a technical summary with dialogue pasted on.
- [ ] It is original, specific and enjoyable without being repetitive.
- [ ] It is explicitly fictional and never substitutes for actual test,
  runtime, cost, release or review evidence.
- [ ] The exact chapter is included with the candidate; prior accepted
  chapters are unchanged, and the notice and format requirements hold.

Literary quality is a human/editorial condition, not something the
syntactic CI validator can guarantee.
