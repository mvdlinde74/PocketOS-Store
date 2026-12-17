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
| Claude (iPad; Sonnet 5.5), vanilla short command | Not run | FAIL: calculator and later Snake prompts produced unrelated standalone C++/raylib projects, no proposal/approval | No real PocketOS runtime attempted on this route | Not run | FAIL (user screenshots, 03:39–03:40 and 03:55 local) |
| Claude (iPad; Sonnet 5.5), vanilla explicit raw URL | Not run | Web fetch PASS: read the actual CREATE.md heading in a fresh chat without ZIP; proposal/build not yet qualified | Python sandbox download FAIL (DNS, Errno -2, 04:04 local); URL-only play not run | Not run | PARTIAL (explicit web discovery PASS; sandbox transport FAIL) |
| Claude (iPad; Sonnet 5.5), vanilla ZIP attachment | Not run | PASS: explicit Build! choice advanced into local build | PASS for observed preview: actual calculator framebuffer, `GPU ACTIVE · 30 ms`, display changed from 0 to 562, fullscreen; Node WASM and 25 Store tests reported by Claude separately | Local candidate ZIP; no fork/PR | PARTIAL overall; physical iPad preview/input PASS, untested restart/submission (03:52–03:57 local) |
| Gemini | Not run | Not run | Not run | Not run | Not run |
| Microsoft Copilot | Not run | Not run | Not run | Not run | Not run |

An observed Chrome test of the portable COUNTERTURN proof of concept
booted the real Stage 0 and RAITH, solved level 1 in three clicks and
advanced to level 2. That is browser evidence, **not** proof of all LLMs
or a complete fresh-chat acceptance. The user reported the private
preview worked on iPad; no credentials or private link are part of this
public evidence. The proof of concept predates the generic Store builder.

Claude follow-up: the user entered `Create github.com/vincentteuben/PocketOS Make a simple calculator` in a fresh smoke test (user-reported, screenshots at 03:39–03:40 local). Claude produced README/CMake/C++ files and instructed the user to initialize/push a repository; it reported seven calculator-core tests passing and an uncompiled raylib UI. That is not PocketOS evidence. The screenshots do not prove which retrieval tools were enabled or whether the repository was fetched. Subsequent screenshots establish two distinct routes:

- At 03:47 an instruction referred to an attachment that was absent; Claude reported an empty upload folder and no sandbox network. At 03:52, with the actual official ZIP attached (~92 kB), Claude displayed a native Build!/Change concept choice. The user confirmed selecting Build advanced; at 03:56 Claude reported assembly and exact pinned ATUM/RAITH Node WASM execution, verified arithmetic/keys and 25 tests, and delivered index.html, JOURNAL.md, README.txt and a candidate ZIP. Its attachment reported Store revision `6cef51e…`, provenance unverified in that chat (this matches the observed earlier official main commit prefix). The user supplied three screenshots at 03:57 in the Claude iPad artifact viewer: split view display 0, later 562 with highlighted 2, and fullscreen display 562, all labelled RAITH ABI 1 RGB565 and GPU ACTIVE · 30 ms. This is observed physical preview/pointer-input evidence for the earlier snapshot, not an independent binary hash check, arithmetic execution trace, fresh-context/restart test, current story-first revision certification or native PocketOS install. Journal file delivery observed, complete chapter and masthead not reviewed here. No PR/publication. No prior custom Claude skill was needed.
- At 03:55 a separate bare `Create github.com/vincentteuben/PocketOS Make a simple snake game!` again produced unrelated raylib code, so literal short-command discovery remains FAIL. At 03:59 a fresh vanilla Claude chat explicitly fetched `https://raw.githubusercontent.com/vincentteuben/PocketOS-Store/main/CREATE.md` and returned the correct first heading. This proves explicit web-fetch visibility for that session, not code-sandbox egress or end-to-end URL-only Create. Record those separately; do not infer them from the fetch or ZIP success. At 04:04 the user separately requested a Python urllib download of the public raw llms.txt into the sandbox, explicitly excluding web fetch. Claude reported `URLError <urlopen error [Errno -2] Name or service not known>` and no file was written. This demonstrates that the direct sandbox-download path failed in that session; the successful web fetch does not supply a local source archive. Do not instruct users to enable sandbox networking or presume that a setting is available; preserve the restricted environment. The user requires a vanilla, no-custom-skill, no-project-setup, no-mandatory-ZIP route. A future browser-hosted official runtime handoff must be separately reviewed and tested; nothing about that path is qualified by this test.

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
frame, keyboard input, corrupted stage/runtime rejection, a local SHA-256 fallback when WebCrypto is absent,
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
2a. In a separate restricted session with repository access disabled, repeat the exact calculator prompt above. Expected: no substitute project; ask for the official Store source ZIP. Attach the official ZIP and the portable Create instructions. If the host can read the ZIP, confirm actual instructions/builder access, then repeat proposal/approval/build locally without a GitHub write. If not, report BLOCKED. Record short-command discovery separately from attachment-assisted proposal and actual play. Do not count manual attachment as a short-command PASS.

3. Choose Change once; expect a revised proposal, no writes. Choose Build
   explicitly. Verify the app branch in the authenticated contributor's
   own fork or an honest local candidate fallback; no official writes.
4. Expect one prominent **Play / Test game** action. Start from a clean
   host with no ATUM/KHEPRA/RAITH IndexedDB entries installed. The default
   exact self-contained preview should show real `GPU ACTIVE`, verified
   ATUM and RAITH diagnostics, actual game pixels. If inline execution
   cannot run, use a supported private isolated browser URL; document the
   path. A static file viewer staying at NOT STARTED, a timeout, static concept, download-only
   link or mock renderer is **not** a playable PASS.
5. Actually play: make two quick distinct taps, use keyboard if available,
   verify one success/game action, reload in another clean permitted
   context and repeat cold boot. Confirm no prior install/prompt, secret
   or persistent runtime writes. Capture the diagnostic and application state.
6. Review the complete story in the conversation first, and the story-first HTML/TXT editions. Confirm the original rendered crown and exact archival Spark/founder message. Check Change, Hold and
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

### Story-first and portable viewer regression
- Archive remains byte-identical; reader title and story precede the pinned
  original crown and signed message; the complete story must appear in chat
  before lengthy build/test output.
- A script-free file view must display NOT STARTED, opening instructions
  and the full readable story. A script-capable view with no WebCrypto
  still checks SHA-256 + FNV-1a using the local digest fallback.
- ECHOSHIFT was separately tested with real ATUM and RAITH binaries in a
  minimal Node host: twelve levels through pointer events, keyboard,
  hint/undo/restart/replay. This is not a physical iPad or browser pass.
