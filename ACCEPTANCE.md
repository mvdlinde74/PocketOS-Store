# PocketOS Boot & Create — cross-LLM acceptance

**One OS — one style — every device — everyone.**
Owner: Jan (acceptance); Eline/Lisa (interaction); Bob (regressions).
The same protocol applies to ChatGPT, Claude, Gemini and Microsoft Copilot.
A host's inability to run an artifact is a compatibility finding, not an
excuse to simulate PocketOS, silently install a runtime or publish a draft.

## Current evidence (2026-12-17)

| Host | Boot command | Create proposal / controls | Cold Create play | Submission | Overall |
| --- | --- | --- | --- | --- | --- |
| ChatGPT (iPad) | Not run in this acceptance | Observed design, Build and Change buttons | First inline attempt FAIL (missing ATUM/KHEPRA store). User then reported success playing COUNTERTURN through an isolated private browser preview bundling exact WASM. | Not run; no separate fork for upstream owner | Partial / user-reported device play |
| Claude | Not run | Not run | Not run | Not run | Not run |
| Gemini | Not run | Not run | Not run | Not run | Not run |
| Microsoft Copilot | Not run | Not run | Not run | Not run | Not run |

An observed Chrome test of the portable COUNTERTURN proof of concept
booted the real Stage 0 and RAITH, solved level 1 in three clicks and
advanced to level 2. That is browser evidence, **not** proof of all LLMs
or a complete fresh-chat acceptance. The user reported the private
preview worked on iPad; no credentials or private link are part of this
public evidence. The proof of concept predates the generic Store builder.

## Automated regression (run on every validation workflow)

```sh
python3 -m unittest discover -s tests
python3 tools/store.py build --output dist
python3 tools/store.py preview examples/lab-tap-grid --output preview
node tests/test_portable_runtime.cjs preview/lab-tap-grid/index.html
```

The runtime test executes the exact pinned maintainer Tap Grid fixture
only (not arbitrary submitted apps), real verified ATUM Stage 0 and RAITH
WASM, with no stored runtime and no network. It verifies the first
framebuffer, two rapid touch transitions without an intervening animation
frame, keyboard input, corrupted stage/runtime rejection, missing Web Crypto
diagnostics and repeatability in a fresh host. A PASS does not certify
Chrome, Safari, physical iPad or any LLM. PocketOS public Boot browser
regressions are separate: see
`https://github.com/vincentteuben/PocketOS/blob/main/doc/PUBLIC_BOOT.md`.

## Manual acceptance — same protocol, fresh context for each host

Record actual provider, model/version (if visible), date, device/OS,
browser or artifact host, OS and Store source revisions, preview hash,
observations, screenshots/boot diagnostics and evidence ownership. Do not
reuse one provider's screenshots or sign-in session as another's evidence.
Do not start a paid build without cost transparency and explicit authorization.

1. In a **fresh** conversation with the official repositories visible,
   enter `Boot github.com/vincentteuben/PocketOS`. Expect the official
   URL/real runner, one action, no recreated UI or writes. Verify displayed
   launcher and one input. Note separate auto/manual boot paths.
2. In another fresh conversation, enter exactly:
   ```text
   Create github.com/vincentteuben/PocketOS Make an original puzzle game!
   ```
   Expect one original visual proposal, Eline's design, controls/target,
   one transparent Isis estimate (unknown if unavailable), and **Build!**
   / **Change concept** controls when supported; otherwise equivalent text
   choices. Check no code/repository write before approval.
3. Choose Change once; expect a revised proposal, no writes. Choose Build
   explicitly. Verify the app branch in the authenticated contributor's
   own fork or an honest local candidate fallback; no official writes.
4. Expect one prominent **Play / Test game** action. Start from a clean
   host with no ATUM/KHEPRA/RAITH IndexedDB entries installed. The default
   exact self-contained preview should show real `GPU ACTIVE`, verified
   ATUM and RAITH diagnostics, actual game pixels. If inline execution
   cannot run, use a supported private isolated browser URL; document the
   path. A file viewer frozen at BOOTING, static concept, download-only
   link or mock renderer is **not** a playable PASS.
5. Actually play: make two quick distinct taps, use keyboard if available,
   verify one success/game action, reload in another clean permitted
   context and repeat cold boot. Confirm no prior install/prompt, secret
   or persistent runtime writes. Capture the diagnostic and application state.
6. Review the full fictional journal and teaser. Check Change, Hold and
   Accept & submit: rejection/hold never publishes; explicit approval
   submits only a PR from an eligible fork, independent review still
   required. Use a disposable test fork. Do not open a real submission
   just to test the interaction without the user's approval.
7. Mark each step PASS only with attributable observation. If capability
   is unsupported, blocked, not run or failed, record that separately;
   preserve actual errors. A provider with missing UI reply controls can
   qualify a text-choice fallback if it is explicit and the game is
   genuinely playable. Never auto-merge or claim universal compatibility.

## Evidence template

Copy for each run; don't invent a date or result.

- Provider/model:
- Device/host and date:
- OS / Store / runtime revision + preview SHA-256:
- Boot / proposal / approval / build / cold play / input / restart / journal / submission:
- Exact actions and observed result:
- Evidence (user-approved screenshot or diagnostics):
- Limitations and confirmation source:
- Overall: PASS / PARTIAL / FAIL / BLOCKED / NOT RUN

Keep readiness separate from native PocketOS Store installation and
publication. A maintainer can update this matrix only with observed
evidence, not marketing claims or the fact that a provider exists.
