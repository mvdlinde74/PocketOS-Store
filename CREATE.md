# Create: from idea to playable preview

**One idea. One proposal. One decision at a time.**

This is the host-independent interaction contract for
`Create github.com/vincentteuben/PocketOS <your original idea>`.
It is not a second application renderer or a claim that every LLM host can
execute the original RAITH runner.

## Before the proposal: verify source access
A cold chat may interpret "Create github.com/..." as a request to create a new repository, without retrieving the existing source. In an unconfigured chat, prefer this explicit entry command:
```text
Read https://raw.githubusercontent.com/vincentteuben/PocketOS-Store/main/llms.txt and create a simple calculator for PocketOS.
```
Replace only the app idea. This is a retrieval-first alternative, not a
claim that the literal shorthand works everywhere.

**Vanilla host source ladder (no custom skill or account configuration required):**
1. Use available web/repository read tools to fetch the actual raw entry and
   the linked documents. A successful web fetch is not sandbox network egress.
2. Before claiming a real build, obtain the exact official source ZIP or
   tracked files in the code execution workspace, using supported actual file
   transfer or a sandbox download of the official archive. Record the source
   revision and verify the builder's pinned runtime integrities. No credentials,
   model transcription of runtime bytes, or fabricated source.
3. If web fetch is available but the sandbox cannot retrieve files, report
   the specific transport limitation. If the official [Browser Preview Lab handoff](BROWSER_PREVIEW.md) is deployed and verified, use actual public text specifications and the isolated draft route without a ZIP. Do not claim a Store build or validation. If neither route can be used, offer the official ZIP attachment. A custom skill is never required.
4. Distinguish source access, local build, actual preview execution, and
   publication. The user's Create command does not authorize upstream writes.

Read the actual Store
files (from official repository tools, browser retrieval, or a user-attached
official source archive) before treating a request as PocketOS Create.
Show the actual source revision if known; otherwise mark attachment
provenance unverified. If document access and the alternate verified handoff are blocked, ask the user to attach the
[official Store source ZIP](https://github.com/vincentteuben/PocketOS-Store/archive/refs/heads/main.zip).
If the host cannot read/extract it either, stop and say why. Do not generate
a standalone simulator, raylib project, alternative renderer or unrelated
repository. No GitHub write access is separate: an accessible archive can
be used locally with Python 3 and Node.js; no fork/PR is claimed.
Use the [portable Create instructions](https://github.com/vincentteuben/PocketOS/blob/main/doc/create-handoff.txt)
if the assistant does not discover the protocol from the short command.

## The conversation

| State | What the user sees | What happens next |
|---|---|---|
| Proposal | Eline's single visual concept, the objective, controls, supported target and one Isis cost estimate; **Build!** and **Change concept** controls | No writes or code generation yet. Wait for explicit build approval. |
| Authorized | “Hey ho, let's go!”, “Push to main!” or **Build** | Verify the user's own fork and create `app/<id>`; never treat this as upstream write permission. |
| Building | Full readable fictional episode first, then concise engineering progress | Draft and present the complete story immediately after build approval, before long build/test work; build only the approved app. |
| Preview | One prominent **Play / Test game** action, actual preview, simple controls, explicit runtime status and links to the already delivered story | Let the user play first. Offer **Accept & submit**, **Change**, or **Hold** after the candidate is available. |
| Accepted by author | The accepted version and commit, known limitations and the journal | With explicit submission approval, open a PR from their own fork. The PR is not Store acceptance. |
| Under review | PR link and evidence/check status | Independent maintainer reviews source, capabilities, license, journal and runtime evidence; no automatic merge. |
| Listed | A maintainer merged the exact app on official main | Catalogue eligibility only; public deployment, download and native integration are separate. |

**Build approval is distinct from app acceptance and submission.** If the
user only says “I accept”, offer submission (or wait for permission).
If they explicitly say **Accept & submit** after seeing the candidate, that
authorizes submission of that revision, not its merge. A change request
reopens that draft in the same fork. Hold/reject leaves it unpublished.
Never ask them to choose ten settings before proposing a sensible default;
ask only for a missing requirement that materially changes the proposal.

## Proposal card

Use the host’s real clickable reply buttons when available: **Build!** and
**Change concept**. Each must perform its advertised conversation action. If
the host has no reply controls, provide the two equivalent short reply phrases.
Do not add an extra confirmation after the user has explicitly chosen Build.

**Eline** — one original visual concept. Show an actual concept render if
supported by the host; otherwise use a clearly labelled text concept or
UI description, never pass it off as an actual generated image or running
app. Use the exact original pinned PocketOS crown SVG when available; otherwise use the PocketOS wordmark, never a generic crown icon or emoji. Keep one task, one clear action, readable labels, large touch targets,
consistent spacing, predictable keyboard/touch controls and meaningful
feedback. Respect the 800×480 RGB565 supported surface; test contrast,
clipping and keyboard/touch where real execution is available.

**Isis** — one cost estimate in the user's currency. Quote the selected
provider/model, pricing source and assumptions, expected number of build
and revision attempts, and an estimated range. If provider, pricing or
usage are unknown, label the monetary value unknown. Do not invent token
balances, convert currencies without a rate, guarantee a bill, or display
AI charges as a PocketOS fee. User's LLM provider charges may apply;
PocketOS does not charge for generation or submission. Before expanding
scope or repeating an expensive generation, explain the new estimate and
ask before proceeding. No background spending.

**Example output layout** (replace placeholders with actual facts):

> **My app — visual concept**  
> [Original design concept, or explicitly labelled text concept]  
> Controls: [keys and touch actions] · Target: RAITH web v1  
> **Isis:** estimated LLM cost: [range or unknown], [assumptions].  
> **Next:** Build (“Hey ho, let's go!”) or Change.

## First playable preview

Immediately after Build approval, draft and present the **full readable
fictional episode directly in the conversation**, before lengthy build/test
work where streaming is supported. If the host cannot stream during work,
put the story first in the completed response. Title and prose before
branding, implementation status and controls. Never force the user to
open a file just to begin reading. Preserve the byte-identical archival
JOURNAL.md/TXT; JOURNAL.html and STORY.txt are story-first reading editions.
The HTML reader renders Vincent's pinned original SVG and exact signed
message at the end; the archival ASCII remains available separately.

Keep the preview output small: app name/version, one prominent **Play / Test
game** action pointing to the actual playable preview, one-line keyboard/touch
controls and honest qualification status. A button must open a real executable
preview, not a static mockup or a download that cannot execute scripts.

The default Store builder now generates a self-contained `index.html`.
It includes the pinned, verified ATUM Stage 0 and RAITH ABI 1 WASM, boots
from RAM without IndexedDB, an installer, or a runtime network fetch, and
uses the original RAITH framebuffer/presenter. The bounded legacy
read-only runtime route is available as `installed.html`, never required
for the normal Create journey. Do not have the LLM reproduce/truncate the
runtime bytes; transfer the actual built file.

Prefer an executable isolated in-chat artifact when the host really
supports WebAssembly and JavaScript. The portable loader preserves SHA-256 verification through a local SHA-256 implementation when WebCrypto is unavailable. If it does not, offer one direct
link to a private, separate-origin executable browser preview where the
user authorized private testing and the host provides such a facility.
A provider's sign-in gate may still apply; disclose it. When neither is
available, deliver the exact self-contained file with opening instructions
(full browser, not a non-executing file viewer). If scripts are blocked the initial status stays NOT STARTED and the story is visible without scripts. On boot error or timeout, show real diagnostics. Offer the visual concept or a verified actual first-frame image as a clearly labelled non-playable fallback. Do not
mislabel a download as an instant launch or silently publish the app.

Run only on a disposable separate origin/profile, without unrelated
authenticated sessions, repository credentials, secrets or real user data.
No privileged bridge. The exact runtime integrity and real first framebuffer
must be tested in the host before saying it ran; a user-reported play test is
evidence of that specific host/device only. See [SECURITY.md](SECURITY.md).

Point to `README.txt` for opening instructions, `preview.json` for hashes
and build status, and JOURNAL.html / STORY.txt for the story-first reading editions. Keep the byte-identical canonical JOURNAL.md / JOURNAL.txt available as archival files. Never require a retry
of a broken viewer as the only option. No claims of
publication, native installation, or independent approval. Keep the **Play**,
**Change**, and **Hold** actions accessible; ask for explicit **Accept &
submit** after the candidate has been tried. See [LLM acceptance](ACCEPTANCE.md).

### When something is unavailable

- **No GitHub write access:** keep candidate files local/downloadable;
  show that no branch or PR was created. Do not ask for admin credentials.
- **Unsupported camera, audio, filesystem, network or native request:**
  explain the current v1 drawing/input limit and propose an achievable
  alternative or wait for a qualified capability path.
- **Boot error or host cannot execute HTML:** use the exact bundled preview
  in a compatible private browser, if available; expose real diagnostics and
  mark that host **not run** or **failed**. Do not install a runtime merely to
  play, invent WASM or swap in Canvas or another renderer.
- **Validation error:** show the actionable error, fix the candidate
  without changing upstream infrastructure, then run checks again.
- **User rejects or pauses:** no PR, official catalogue entry or public
  story. Only publish after explicit author acceptance and independent
  maintainer approval.
- **PR blocked or rejected:** preserve the private/draft intent, report
  the reason and offer a revision or withdrawal. Never bypass rulesets.

## The PocketOS office journal

**The PocketOS Chronicles — Come for the apps. Stay for the story.**

An original app is the next episode of the fictional PocketOS company
serial. Apply the mandatory [editorial contract and checklist](JOURNAL_FORMAT.md):
character-driven scenes, ongoing story arcs, authentic voices and a
standalone payoff. Write for the pleasure of reading, not to pressure
people into spending or generating more apps. Include one `apps/<id>/JOURNAL.md` in the same fork branch, after
build authorization, and present the complete readable chapter before building. Storytelling is
part of the pleasure, not a substitute for engineering or evidence.

- Read [the established fictional team](https://github.com/vincentteuben/PocketOS/blob/main/doc/TEAM.md) (when available; otherwise use the public project team description) and a bounded sample (e.g. three) of the latest accepted Store stories in chronological official PR merge/commit order, oldest of that sample first, not alphabetical app ID. Maintain character voices, the existing setting, consequences and a thread that the next episode can continue. For simultaneous submissions that did not have access to each other, write parallel/interleaved scenes, not an invented episode sequence. Do not assign a new shared mutable index. If an earlier story or chronology is unavailable, state that rather than invent its content.
- Begin every archival Markdown chapter with Vincent's exact fenced ASCII crown from
  [SPARK.txt](SPARK.txt), immediately followed by the signed message in
  [FOUNDER_MESSAGE.txt](FOUNDER_MESSAGE.txt) between Markdown horizontal rules.
  Frank guards the message. Eline verifies the design, CP guards the original,
  and Senta checks clear short sentences, brief paragraphs and plain Markdown.
- Write a short, genuinely enjoyable chapter (roughly 500–900 words by
  default; a shorter, stronger story is welcome) with scene-setting,
  natural dialogue, absurd office humour, a small turning point or
  running gag, and an ending that invites a next episode. Do not
  produce a technical changelog disguised as a novel or repeat the
  same formula each time.
- The accepted app's functionality may inspire fiction, but declare
  the story fictional. Never claim real Git actions, builds, tests,
  user behaviour, prices, security certification or approval inside
  the fiction. Report the factual evidence **separately** in chat/PR.
- Use only fictional characters and safe public project context. No
  secrets, private conversations, real personal details, real-world
  personal accusations, or presumed user emotions. User-specific
  story material requires explicit permission; default to omitting it.
- A draft chapter stays in the app fork with the candidate; present the complete readable text immediately after build authorization and let the user review it before submission. A rejected
  app's chapter is not official canon. Only merged submissions become
  canonical; accepted chapters are not silently rewritten.
- An app update appends a new clearly titled chapter to that app's
  existing journal, preserving prior accepted text, rather than
  replacing old episodes. Fifty different forks need not share one
  writable journal file.

Use the format in [JOURNAL_FORMAT.md](JOURNAL_FORMAT.md). The builder
includes the original UTF-8 journal as a non-executable Markdown download;
a human reviewer decides whether it fits the serial. The validation
check enforces file presence, size and basic shape, not literary quality
or factual truth.
